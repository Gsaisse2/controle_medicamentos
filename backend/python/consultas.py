# buscar_medicamentos, listar_historico_tabulado, listar_medicamentos
from db import conectar
from mysql.connector import Error
from tabulate import tabulate
import csv
import os
from datetime import datetime

# Busca medicamentos filtrando por nome, laboratório e/ou faixa de preço.
def buscar_medicamentos(nome=None, laboratorio=None, preco_min=None, preco_max=None):
    try:
        conn = conectar()
        if not conn:
            print("Erro: não foi possível conectar ao banco de dados.")
            return# Sai da função se a conexão falhar
        cursor = conn.cursor()

        sql = "SELECT id, nome, laboratorio, dosagem, qtd_estoque, preco_original FROM medicamentos WHERE 1=1"# Condição sempre verdadeira para facilitar a adição de filtros
        params = []# Lista de parâmetros para a query

        if nome:
            sql += " AND nome LIKE %s"# Filtro por nome
            params.append(f"%{nome}%")# Usa LIKE para busca parcial
        if laboratorio:# Filtro por laboratório
            sql += " AND laboratorio LIKE %s"# Adiciona condição 
            params.append(f"%{laboratorio}%")# Usa LIKE para busca parcial
        if preco_min is not None:# Filtro por preço mínimo
            sql += " AND preco_original >= %s"# Adiciona condição
            params.append(preco_min)# Adiciona valor do preço mínimo
        if preco_max is not None:# Filtro por preço máximo
            sql += " AND preco_original <= %s"# Adiciona condição
            params.append(preco_max)# Adiciona valor do preço máximo

        cursor.execute(sql, tuple(params))
        resultados = cursor.fetchall()# Busca os medicamentos com os filtros aplicados

        if not resultados:# Nenhum medicamento encontrado
            print("Nenhum medicamento encontrado.")
            return

        for med in resultados:# Exibe os medicamentos encontrados
            id_, nome, lab, dosagem, estoque, preco = med
            print(f"ID:{id_:3} | {nome:20} | {lab:15} | {dosagem:7} | Estoque:{estoque:5} | Preço:{preco:.2f}")

    except Error as e:
        print("Erro na busca:", e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

#Lista todas as movimentações em formato tabulado. Se medicamento_id for fornecido, mostra apenas aquele medicamento.
def listar_historico_tabulado(medicamento_id=None): 
    try:
        conn = conectar()
        if not conn:
            print("Erro: não foi possível conectar ao banco de dados.")
            return# Sai da função se a conexão falhar
        cursor = conn.cursor()

        if medicamento_id:
            # Verifica se o medicamento existe
            cursor.execute("SELECT nome, qtd_estoque FROM medicamentos WHERE id = %s", (medicamento_id,))
            resultado = cursor.fetchone()
            if not resultado:
                print("Medicamento não encontrado.")
                return
            medicamentos = [(medicamento_id, resultado[0], resultado[1])]
        else:
            # Pega todos os medicamentos
            cursor.execute("SELECT id, nome, qtd_estoque FROM medicamentos")
            medicamentos = cursor.fetchall()
            if not medicamentos:
                print("Nenhum medicamento cadastrado.")
                return

        for med_id, nome, estoque_atual in medicamentos:
            # Busca o histórico
            cursor.execute("""
                SELECT tipo, quantidade, data_movimentacao, observacao
                FROM historico_movimentacoes
                WHERE medicamento_id = %s
                ORDER BY data_movimentacao ASC
            """, (med_id,))
            movimentacoes = cursor.fetchall()

            print(f"\nHistórico para {nome}")
            print("="*70)
            print(f"{'Data':20} | {'Tipo':7} | {'Qtd':5} | {'Estoque':7} | Observação")
            print("-"*70)

            if not movimentacoes:
                print("Nenhum registro.")
                continue

            estoque_corrente = 0
            for mov in movimentacoes:
                tipo, quantidade, data, obs = mov
                estoque_corrente = estoque_corrente + quantidade if tipo == 'entrada' else estoque_corrente - quantidade
                obs_texto = obs if obs else ""
                print(f"{str(data):20} | {tipo.upper():7} | {quantidade:5} | {estoque_corrente:7} | {obs_texto}")

            print("="*70)
            print(f"Estoque atual: {estoque_atual}")

    except Error as e:
        print("Erro ao listar histórico:", e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

#lista os medicamentos com opçao de exportação para CSV.
def listar_medicamentos( 
    id=None,
    nome=None,
    laboratorio=None,
    dosagem=None,
    composicao=None,
    qtd_caixa=None,
    preco_original=None,
    preco_promocional=None,
    qtd_combos=None,
    preco_combo=None,
    data_compra=None,
    qtd_estoque=None,
    criado_em=None,
    atualizado_em=None
):
    conexao = conectar()
    if not conexao:
        print("Erro: falha na conexão com o banco.")
        return

    cursor = conexao.cursor(dictionary=True)

    query = """
        SELECT 
            id,
            nome,
            laboratorio,
            dosagem,
            composicao,
            qtd_caixa,
            preco_original,
            preco_promocional,
            qtd_combos,
            preco_combo,
            data_compra,
            qtd_estoque,
            criado_em,
            atualizado_em
        FROM medicamentos
        WHERE 1=1
    """

    params = []

    if id:
        query += " AND id = %s"
        params.append(id)
    if nome:
        query += " AND nome LIKE %s"
        params.append(f"%{nome}%")
    if laboratorio:
        query += " AND laboratorio LIKE %s"
        params.append(f"%{laboratorio}%")
    if dosagem:
        query += " AND dosagem LIKE %s"
        params.append(f"%{dosagem}%")
    if composicao:
        query += " AND composicao LIKE %s"
        params.append(f"%{composicao}%")
    if qtd_caixa:
        query += " AND qtd_caixa = %s"
        params.append(qtd_caixa)
    if preco_original:
        query += " AND preco_original = %s"
        params.append(preco_original)
    if preco_promocional:
        query += " AND preco_promocional = %s"
        params.append(preco_promocional)
    if qtd_combos:
        query += " AND qtd_combos = %s"
        params.append(qtd_combos)
    if preco_combo:
        query += " AND preco_combo = %s"
        params.append(preco_combo)
    if data_compra:
        query += " AND data_compra = %s"
        params.append(data_compra)
    if qtd_estoque is not None:
        query += " AND qtd_estoque = %s"
        params.append(qtd_estoque)
    if criado_em:
        query += " AND DATE(criado_em) = %s"
        params.append(criado_em)
    if atualizado_em:
        query += " AND DATE(atualizado_em) = %s"
        params.append(atualizado_em)

    query += " ORDER BY nome ASC"

    cursor.execute(query, params)
    resultados = cursor.fetchall()

    if not resultados:
        print("Nenhum medicamento encontrado com os filtros aplicados.")
        conexao.close()
        return

    print(
        tabulate(
            resultados,
            headers={
                "id": "ID",
                "nome": "Nome",
                "laboratorio": "Laboratório",
                "dosagem": "Dosagem",
                "composicao": "Composição",
                "qtd_caixa": "Qtd Caixa",
                "preco_original": "Preço Original",
                "preco_promocional": "Preço Promocional",
                "qtd_combos": "Qtd Combos",
                "preco_combo": "Preço Combo",
                "data_compra": "Data Compra",
                "qtd_estoque": "Qtd Estoque",
                "criado_em": "Criado Em",
                "atualizado_em": "Atualizado Em"
            },
            tablefmt="fancy_grid"
        )
    )

    exportar = input("Deseja exportar este resultado para CSV? (s/n): ").strip().lower()
    if exportar == "s":
        pasta_export = os.path.join(os.path.dirname(__file__), "..", "export")
        os.makedirs(pasta_export, exist_ok=True)

        nome_arquivo = f"medicamentos_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        caminho_arquivo = os.path.abspath(os.path.join(pasta_export, nome_arquivo))

        with open(caminho_arquivo, mode="w", newline="", encoding="utf-8") as arquivo_csv:
            writer = csv.DictWriter(arquivo_csv, fieldnames=resultados[0].keys())
            writer.writeheader()
            writer.writerows(resultados)

        print(f"Arquivo exportado com sucesso: {caminho_arquivo}")

    conexao.close()
