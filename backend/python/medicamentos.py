from db import conectar
from mysql.connector import Error

def inserir_medicamento(dados): #função para inserir medicamento no banco de dados
    try:
        conn = conectar()#variável de conexão com o banco de dados
        if not conn:
            print("Erro: não foi possível conectar ao banco de dados.")
            return# Sai da função se a conexão falhar
        cursor = conn.cursor()#cria o cursor para executar comandos SQL
        sql = """
            INSERT INTO medicamentos
            (nome, laboratorio, dosagem, composicao, qtd_caixa,
            preco_original, preco_promocional, qtd_combos, preco_combo,
            data_compra, qtd_estoque)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s) #passa os valores como parâmetros de dentro da tupla
        """
        cursor.execute(sql, dados)#executa o comando SQL com os dados fornecidos
        conn.commit()#confirma a transação no banco de dados
        print("Medicamento inserido com sucesso.") #mensagem de sucesso

    except Error as e:#tratamento de erro
        print(f"Erro ao inserir medicamento: {e}")
        if conn:#verifica se a conexão existe antes de tentar desfazer a transação
            conn.rollback()  # desfaz a transação se deu erro
    finally:    
        cursor.close()#fecha o cursor
        conn.close()#fecha a conexão com o banco de dados
