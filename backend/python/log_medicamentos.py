from db import conectar  # sua função que conecta ao MySQL
from tabulate import tabulate

def listar_log_medicamentos():
    conexao = conectar()
    if not conexao:
        return

    cursor = conexao.cursor(dictionary=True)
    cursor.execute("""
        SELECT id, medicamento_id, campo_alterado, valor_antigo, valor_novo, alterado_por, data_alteracao
        FROM log_medicamentos
        ORDER BY data_alteracao DESC
    """)
    registros = cursor.fetchall()
    conexao.close()

    if not registros:
        print("Nenhum registro de log encontrado.")
        return

    tabela = [[r["id"], r["medicamento_id"], r["campo_alterado"], r["valor_antigo"],
               r["valor_novo"], r["alterado_por"], r["data_alteracao"]] for r in registros]

    print(tabulate(tabela, headers=["ID", "Medicamento", "Campo", "Valor Antigo", "Valor Novo", "Alterado Por", "Data"], tablefmt="grid"))
