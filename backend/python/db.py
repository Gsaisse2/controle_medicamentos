import os
import mysql.connector
from mysql.connector import Error
from getpass import getpass



def conectar():
    try:
        # tenta ler a senha da variável de ambiente; se não estiver setada, pede ao usuário sem eco
        password = os.environ.get('DB_PASSWORD') or getpass('Digite a senha do banco de dados: ')

        conexao = mysql.connector.connect(
            host='localhost',
            user='root',
            password=password,
            database='controle_medicamentos'
        )
        return conexao
    except Error as e:
        print('Erro na conexão:', e)
        return None