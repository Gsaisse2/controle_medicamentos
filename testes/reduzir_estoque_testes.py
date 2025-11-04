import sys
import os

caminho_modulos = os.path.abspath("../backend/python")
sys.path.append(caminho_modulos)

from medicamentos import salvar_medicamento 

# Dados do mesmo medicamento tentando reduzir estoque
reduzir_estoque = (
    "Dipirona",          # nome
    "Lab Teste",         # laboratorio
    "500mg",             # dosagem (mesmo)
    "Dipirona 500mg",    # composicao (mesmo)
    1,                  # qtd_caixa
    12.50,               # preco_original
    9.50,                # preco_promocional
    0,                   # qtd_combos
    0.00,                # preco_combo
    "2025-11-04",        # data_compra
    -10                  # qtd_estoque negativa → tentará reduzir
)

salvar_medicamento(reduzir_estoque)
