from db import conectar
from tabulate import tabulate
import csv
import os
from datetime import datetime

# Lista o log de alterações dos medicamentos com filtros opcionais e exportação para CSV.
def listar_log_medicamentos(
    medicamento_id=None,
    nome_medicamento=None,
    campo_alterado=None,
    valor_antigo=None,
    valor_novo=None,
    alterado_por=None,
    data_inicio=None,
    data_fim=None,
    interativo=True
):
    conexao = conectar()
    if not conexao:
        print("Erro: falha na conexão com o banco.")
        return

    cursor = conexao.cursor(dictionary=True)

    query = """
        SELECT 
            l.id,
            m.nome AS nome_medicamento,
            l.campo_alterado,
            l.valor_antigo,
            l.valor_novo,
            l.alterado_por,
            l.data_alteracao
        FROM log_medicamentos l
        JOIN medicamentos m ON l.medicamento_id = m.id
        WHERE 1=1
    """
    params = []

    if medicamento_id:
        query += " AND l.medicamento_id = %s"
        params.append(medicamento_id)
    if nome_medicamento:
        query += " AND m.nome LIKE %s"
        params.append(f"%{nome_medicamento}%")
    if campo_alterado:
        query += " AND l.campo_alterado LIKE %s"
        params.append(f"%{campo_alterado}%")
    if valor_antigo:
        query += " AND l.valor_antigo LIKE %s"
        params.append(f"%{valor_antigo}%")
    if valor_novo:
        query += " AND l.valor_novo LIKE %s"
        params.append(f"%{valor_novo}%")
    if alterado_por:
        query += " AND l.alterado_por LIKE %s"
        params.append(f"%{alterado_por}%")
    if data_inicio:
        query += " AND l.data_alteracao >= %s"
        params.append(data_inicio)
    if data_fim:
        query += " AND l.data_alteracao <= %s"
        params.append(data_fim)

    query += " ORDER BY l.data_alteracao DESC"

    cursor.execute(query, params)
    logs = cursor.fetchall()

    if not logs:
        print("Nenhum registro encontrado com os filtros aplicados.")
        conexao.close()
        return

    print(
        tabulate(
            logs,
            headers={
                "id": "ID Log",
                "nome_medicamento": "Medicamento",
                "campo_alterado": "Campo Alterado",
                "valor_antigo": "Valor Antigo",
                "valor_novo": "Valor Novo",
                "alterado_por": "Alterado Por",
                "data_alteracao": "Data da Alteração"
            },
            tablefmt="fancy_grid"
        )
    )

    if interativo:
        exportar = input("Deseja exportar este log para CSV? (s/n): ").strip().lower()
        if exportar == "s":
            pasta_export = os.path.join(os.path.dirname(__file__), "..", "export")
            os.makedirs(pasta_export, exist_ok=True)

            nome_arquivo = f"log_medicamentos_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            caminho_arquivo = os.path.abspath(os.path.join(pasta_export, nome_arquivo))

            with open(caminho_arquivo, mode="w", newline="", encoding="utf-8") as arquivo_csv:
                writer = csv.DictWriter(arquivo_csv, fieldnames=logs[0].keys())
                writer.writeheader()
                writer.writerows(logs)

            print(f"Arquivo exportado com sucesso: {caminho_arquivo}")

    conexao.close()
