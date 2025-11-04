import sys
import os

caminho_backend = os.path.abspath("../backend/python")
sys.path.append(caminho_backend)

from medicamentos import salvar_medicamento, excluir_medicamento

# ======== TESTE 1: Inserir novo medicamento ========
dados = (
    "Paracetamol",      # nome
    "pyPharsma",        # laboratorio
    "500mg",            # dosagem
    "Paracetamol 500mg",# composicao
    20,                 # qtd_caixa
    14.90,              # preco_original
    0.0,                # preco_promocional
    0,                  # qtd_combos
    0.0,                # preco_combo
    "2025-11-04",       # data_compra
    10                  # qtd_estoque
)
salvar_medicamento(dados)

print("\n=== TESTE 1: Inserir novo medicamento ===")
salvar_medicamento(dados)

# ======== TESTE 2: Inserção do mesmo medicamento (soma estoque) ========
dados_soma = (
    "Novo",
    "Lab Novo",
    "500mg",
    "Composição Novo",
    10,
    20.0,
    18.0,
    0,
    0.0,
    "2025-11-04",
    5
)
print("\n=== TESTE 2: Inserir novamente para somar estoque ===")
salvar_medicamento(dados_soma)

# ======== TESTE 3: Atualizar campos do medicamento (usando salvar_medicamento) ========
# Somente altera preço/promocional e dosagem, sem mexer no estoque
dados_atualiza = (
    "Teste Medicamento",
    "Lab Teste",
    "550mg",  # nova dosagem
    "Composição teste",
    10,
    22.0,    # novo preço original
    20.0,    # novo preço promocional
    0,
    0.0,
    "2025-11-04",
    0        # não altera estoque aqui
)
print("\n=== TESTE 3: Atualizar campos do medicamento ===")
salvar_medicamento(dados_atualiza)

# ======== TESTE 4: Exclusão com senha ========
print("\n=== TESTE 4: Testar exclusão com senha ===")
# Supondo que o ID do medicamento seja 1 (ajuste conforme seu DB)
excluir_medicamento(medicamento_id=1, senha_admin='1234')
