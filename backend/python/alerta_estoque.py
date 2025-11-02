# alerta_estoque.py
from db import conectar
from mysql.connector import Error

def alerta_estoque(limite=10):
    """
    Lista medicamentos com estoque menor ou igual ao limite.
    """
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
