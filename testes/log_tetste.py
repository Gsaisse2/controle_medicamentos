import sys
import os

# Caminho do backend
caminho_modulos = os.path.abspath("../backend/python")
sys.path.append(caminho_modulos)

from log_medicamentos import listar_log_medicamentos

# Exemplo 1: tudo
listar_log_medicamentos()

# Exemplo 2: filtro por campo
listar_log_medicamentos(campo_alterado="preco_original")

# Exemplo 3: filtro combinado
listar_log_medicamentos(
    nome_medicamento="Paracetamol",
    alterado_por="Lilith",
    data_inicio="2025-11-01",
    data_fim="2025-11-04"
)
