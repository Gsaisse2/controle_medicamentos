#movimentar_estoque, alerta_estoque
from db import conectar
from mysql.connector import Error
from tabulate import tabulate
import csv
import os
from datetime import datetime

#função para registrar movimentação de estoque
def movimentar_estoque(medicamento_id, tipo, quantidade, observacao=None):
    if tipo not in ('entrada', 'saida'): #verifica se o tipo é válido
        print("Erro: tipo deve ser 'entrada' ou 'saida'.")
        return

    if quantidade <= 0:#verifica se a quantidade é válida
        print("Erro: quantidade deve ser maior que zero.")
        return

    try:#bloco try para tratar erros
        conn = conectar()#Variavel deconexão com o banco de dados
        if not conn:
            print("não foi possível conectar ao banco de dados.")
            return# Sai da função se a conexão falhar
        cursor = conn.cursor()
        
        # Pega o estoque atual
        cursor.execute("SELECT qtd_estoque FROM medicamentos WHERE id = %s", (medicamento_id,))
        resultado = cursor.fetchone()#verifica se o medicamento existe
        if not resultado:
            print("Medicamento não encontrado.")
            return
        estoque_atual = resultado[0]

        # Calcula novo estoque
        if tipo == 'entrada':
            novo_estoque = estoque_atual + quantidade
        else:  # 'saida'
            if quantidade > estoque_atual:
                print("Erro: não há estoque suficiente para saída.")
                return
            novo_estoque = estoque_atual - quantidade # Calcula novo estoque

        # Atualiza estoque
        cursor.execute("UPDATE medicamentos SET qtd_estoque = %s WHERE id =  %s", (novo_estoque, medicamento_id))

        # Registra histórico
        cursor.execute("""
            INSERT INTO historico_movimentacoes
            (medicamento_id, tipo, quantidade, data_movimentacao, observacao)
            VALUES (%s, %s, %s, NOW(), %s)
        """, (medicamento_id, tipo, quantidade, observacao))

        conn.commit()#confirma a transação no banco de dados
        print(f"Movimentação registrada: {tipo} de {quantidade} unidades. Estoque novo: {novo_estoque}")

    except Error as e:#tratamento de erro
        print("Erro na movimentação:", e)
        if conn:
            conn.rollback()
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

#Lista medicamentos com estoque menor ou igual ao limite.
def alerta_estoque(limite=10): 
 
    try:
        conn = conectar()
        if not conn:
            return
        cursor = conn.cursor()

        cursor.execute("SELECT id, nome, qtd_estoque FROM medicamentos WHERE qtd_estoque <= %s", (limite,))
        resultados = cursor.fetchall()

        if not resultados:
            print("Nenhum medicamento com estoque baixo.")
            return

        print("Medicamentos com estoque baixo:")
        for id_, nome, estoque in resultados:
            print(f"ID:{id_:3} | {nome:20} | Estoque:{estoque}")

    except Error as e:
        print("Erro no alerta de estoque:", e)
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
