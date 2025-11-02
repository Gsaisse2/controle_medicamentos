# historico_tabulado_flex.py
from db import conectar
from mysql.connector import Error

def listar_historico_tabulado(medicamento_id=None):
    """
    Lista todas as movimentações em formato tabulado.
    Se medicamento_id for fornecido, mostra apenas aquele medicamento.
    """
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
