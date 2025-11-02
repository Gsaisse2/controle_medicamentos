import mysql.connector
from mysql.connector import Error

def conectar():
    try:
        conexao = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Gsaisse@",
            database="controle_medicamentos"
        )
        return conexao
    except Error as e:
        print("Erro na conexão:", e)
        return None
