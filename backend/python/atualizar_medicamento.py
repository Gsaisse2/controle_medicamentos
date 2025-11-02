from db import conectar  # seu arquivo com a função acima

def atualizar_medicamento(medicamento_id, alterado_por="sistema", **dados_novos):
    conexao = conectar()
    if not conexao:
        return

    cursor = conexao.cursor(dictionary=True)

    # Pega dados atuais
    cursor.execute("SELECT * FROM medicamentos WHERE id = %s", (medicamento_id,))
    medicamento_atual = cursor.fetchone()
    if not medicamento_atual:
        print("Medicamento não encontrado.")
        conexao.close()
        return

    # Registra alterações no log
    for campo, novo_valor in dados_novos.items():
        valor_antigo = medicamento_atual.get(campo)
        if valor_antigo != novo_valor:
            cursor.execute("""
                INSERT INTO log_medicamentos
                (medicamento_id, campo_alterado, valor_antigo, valor_novo, alterado_por)
                VALUES (%s, %s, %s, %s, %s)
            """, (medicamento_id, campo, str(valor_antigo), str(novo_valor), alterado_por))

    # Atualiza o medicamento
    set_clause = ", ".join([f"{campo} = %s" for campo in dados_novos])
    valores = list(dados_novos.values()) + [medicamento_id]
    cursor.execute(f"UPDATE medicamentos SET {set_clause} WHERE id = %s", valores)

    conexao.commit()
    conexao.close()
    print("Medicamento atualizado e log registrado com sucesso.")
