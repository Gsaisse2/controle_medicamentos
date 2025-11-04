from db import conectar
from mysql.connector import Error
from datetime import datetime

# Insere ou atualiza um medicamento no banco de dados.
def salvar_medicamento(dados, alterado_por="sistema"):
    """
    Insere um novo medicamento ou atualiza estoque se já existir
    (mesmo nome e laboratório). Não permite reduzir estoque existente.
    
    Estrutura esperada da tupla 'dados':
    (nome, laboratorio, dosagem, composicao, qtd_caixa,
     preco_original, preco_promocional, qtd_combos, preco_combo,
     data_compra, qtd_estoque)
    """
    try:
        conn = conectar()
        if not conn:
            print("Erro: não foi possível conectar ao banco de dados.")
            return
        cursor = conn.cursor(dictionary=True)

        # Normaliza tipos
        nome = str(dados[0]).strip()
        laboratorio = str(dados[1]).strip()
        dosagem = str(dados[2]).strip()
        composicao = str(dados[3]).strip() if dados[3] else None
        qtd_caixa = int(dados[4])
        preco_original = float(dados[5])
        preco_promocional = float(dados[6]) if dados[6] else 0.0
        qtd_combos = int(dados[7]) if dados[7] else 0
        preco_combo = float(dados[8]) if dados[8] else 0.0
        data_compra = str(dados[9])
        qtd_estoque_novo = int(dados[10])

        # Verifica se já existe
        cursor.execute(
            "SELECT id, qtd_estoque FROM medicamentos WHERE nome = %s AND laboratorio = %s",
            (nome, laboratorio)
        )
        existente = cursor.fetchone()

        if existente:
            # Somar estoque existente
            novo_estoque = existente['qtd_estoque'] + qtd_estoque_novo
            if novo_estoque < 0:
                print(f"Erro: não é permitido reduzir estoque existente ({existente['qtd_estoque']} → {novo_estoque})")
                return

            # Atualiza medicamento existente
            cursor.execute("""
                UPDATE medicamentos
                SET qtd_estoque = %s,
                    dosagem = %s,
                    composicao = %s,
                    qtd_caixa = %s,
                    preco_original = %s,
                    preco_promocional = %s,
                    qtd_combos = %s,
                    preco_combo = %s,
                    data_compra = %s,
                    atualizado_em = NOW()
                WHERE id = %s
            """, (
                novo_estoque, dosagem, composicao, qtd_caixa,
                preco_original, preco_promocional, qtd_combos,
                preco_combo, data_compra, existente['id']
            ))
            # Registra log
            cursor.execute("""
                INSERT INTO log_medicamentos
                (medicamento_id, campo_alterado, valor_antigo, valor_novo, alterado_por, data_alteracao)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (existente['id'], 'qtd_estoque', existente['qtd_estoque'], novo_estoque, alterado_por, datetime.now()))

            conn.commit()
            print(f"Estoque do medicamento '{nome}' atualizado com sucesso. Novo estoque: {novo_estoque}")
            return

        # Insere novo medicamento
        cursor.execute("""
            INSERT INTO medicamentos
            (nome, laboratorio, dosagem, composicao, qtd_caixa,
             preco_original, preco_promocional, qtd_combos, preco_combo,
             data_compra, qtd_estoque)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, (
            nome, laboratorio, dosagem, composicao, qtd_caixa,
            preco_original, preco_promocional, qtd_combos, preco_combo,
            data_compra, qtd_estoque_novo
        ))
        conn.commit()
        print(f"Medicamento '{nome}' inserido com sucesso. Estoque: {qtd_estoque_novo}")

    except Error as e:
        print(f"Erro ao salvar medicamento: {e}")
        if conn:
            conn.rollback()
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

# Exclui um medicamento do banco de dados.
def excluir_medicamento(medicamento_id, senha_admin):
    """
    Exclui um medicamento apenas se a senha de administrador estiver correta.
    """
    SENHA_ADMIN = "1234"  # defina sua senha real aqui

    if senha_admin != SENHA_ADMIN:
        print("Senha incorreta. Exclusão cancelada.")
        return

    conn = conectar()
    if not conn:
        print("Erro: falha na conexão com o banco.")
        return

    cursor = conn.cursor(dictionary=True)

    try:
        # Verifica se o medicamento existe
        cursor.execute("SELECT nome FROM medicamentos WHERE id = %s", (medicamento_id,))
        medicamento = cursor.fetchone()
        if not medicamento:
            print("Medicamento não encontrado.")
            return

        # Verifica se há registros dependentes
        cursor.execute(
            "SELECT COUNT(*) AS qtd FROM historico_medicamentos WHERE medicamento_id = %s",
            (medicamento_id,)
        )
        qtd_dependentes = cursor.fetchone()['qtd']
        if qtd_dependentes > 0:
            print(f"Não é possível excluir '{medicamento['nome']}' porque existem {qtd_dependentes} registros de histórico relacionados.")
            return

        # Exclui o medicamento
        cursor.execute("DELETE FROM medicamentos WHERE id = %s", (medicamento_id,))
        conn.commit()
        print(f"Medicamento '{medicamento['nome']}' excluído com sucesso.")

    except Error as e:
        print(f"Erro ao excluir medicamento: {e}")
        if conn:
            conn.rollback()
    finally:
        cursor.close()
        conn.close()