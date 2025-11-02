# historico.py
import sys
import os

# Caminho absoluto da pasta onde estão os módulos
caminho_modulos = os.path.abspath("../python")
sys.path.append(caminho_modulos)

from db import conectar
from mysql.connector import Error

def listar_historico(medicamento_id):# Lista todas as movimentações de um medicamento, ordenadas pela data.
    try:
        conn = conectar()
        if not conn:
           print("Não foi possível conectar ao banco de dados.")
           return# Sai da função se a conexão falhar
        cursor = conn.cursor()

        # Verifica se o medicamento existe
        cursor.execute("SELECT nome FROM medicamentos WHERE id = %s", (medicamento_id,))
        resultado = cursor.fetchone()
        if not resultado:
            print("Medicamento não encontrado.")
            return
        nome_medicamento = resultado[0]

        # Busca o histórico
        cursor.execute("""
            SELECT tipo, quantidade, data_movimentacao, observacao
            FROM historico_movimentacoes
            WHERE medicamento_id = %s
            ORDER BY data_movimentacao ASC
        """, (medicamento_id,))
        movimentacoes = cursor.fetchall()#busca todas as movimentações

        if not movimentacoes:
            print(f"Nenhumm registro para {nome_medicamento}.")
            return

        print(f"Histórico de {nome_medicamento}:")
        for mov in movimentacoes:
            tipo, quantidade, data, obs = mov
            obs_texto = obs if obs else ""
            print(f"{data} - {tipo.upper():7} - {quantidade} unidades - {obs_texto}")

    except Error as e:
        print("Erro ao listar histórico:", e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
