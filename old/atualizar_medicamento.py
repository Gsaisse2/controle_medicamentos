from db import conectar
from datetime import datetime

def atualizar_medicamento(medicamento_id, alterado_por="sistema", **dados_novos):
    """
    Atualiza os dados de um medicamento. Não permite reduzir a quantidade de estoque.
    Registra alterações no log de medicamentos.
    """
    conexao = conectar()
    if not conexao:
        print("Erro: falha na conexão com o banco.")
        return

    cursor = conexao.cursor(dictionary=True)

    # Pega os dados atuais do medicamento
    cursor.execute("SELECT * FROM medicamentos WHERE id = %s", (medicamento_id,))
    medicamento_atual = cursor.fetchone()

    if not medicamento_atual:
        print("Medicamento não encontrado.")
        conexao.close()
        return

    def normalizar_valor(valor):
        if isinstance(valor, (int, float)):
            return round(float(valor), 2)
        elif valor is None:
            return None
        else:
            return str(valor).strip()

    atualizado = False

    for campo, novo_valor in dados_novos.items():
        valor_antigo = medicamento_atual.get(campo)

        valor_antigo_norm = normalizar_valor(valor_antigo)
        valor_novo_norm = normalizar_valor(novo_valor)

        # Bloqueia redução de estoque
        if campo == "qtd_estoque" and valor_novo_norm < valor_antigo_norm:
            print(f"Atualização cancelada: não é permitido reduzir a quantidade de estoque ({valor_antigo_norm} → {valor_novo_norm})")
            continue

        # Registra alteração somente se houver mudança
        if valor_antigo_norm != valor_novo_norm:
            cursor.execute("""
                INSERT INTO log_medicamentos 
                (medicamento_id, campo_alterado, valor_antigo, valor_novo, alterado_por, data_alteracao)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (medicamento_id, campo, str(valor_antigo_norm), str(valor_novo_norm), alterado_por, datetime.now()))
            atualizado = True

    if atualizado:
        # Atualiza os campos modificados
        campos_para_atualizar = {k: v for k, v in dados_novos.items() if k != "qtd_estoque" or v >= medicamento_atual.get("qtd_estoque")}
        if campos_para_atualizar:
            set_clause = ", ".join([f"{campo} = %s" for campo in campos_para_atualizar])
            valores = list(campos_para_atualizar.values()) + [medicamento_id]
            cursor.execute(f"UPDATE medicamentos SET {set_clause} WHERE id = %s", valores)
            conexao.commit()
            print("Medicamento atualizado com sucesso.")
    else:
        print("Nenhum campo foi atualizado.")

    cursor.close()
    conexao.close()
