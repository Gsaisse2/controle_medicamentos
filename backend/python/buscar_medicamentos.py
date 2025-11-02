# buscar_medicamentos.py
from db import conectar
from mysql.connector import Error

def buscar_medicamentos(nome=None, laboratorio=None, preco_min=None, preco_max=None):
    """
    Busca medicamentos filtrando por nome, laboratório e/ou faixa de preço.
    """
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
