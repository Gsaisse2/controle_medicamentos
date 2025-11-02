import sys
import os

# Caminho do backend
caminho_backend = os.path.abspath("../backend/python")
sys.path.append(caminho_backend)

from atualizar_medicamento import atualizar_medicamento

# Teste de atualização
atualizar_medicamento(
    medicamento_id=1,
    preco_original=14.90,
    laboratorio="EdssdesdeeeMS Pharsma",
    qtd_estoque=8,
    alterado_por="Lilith"
)