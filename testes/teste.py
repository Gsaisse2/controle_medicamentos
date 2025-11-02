import sys
import os

# Caminho absoluto da pasta onde estão os módulos
caminho_modulos = os.path.abspath("../backend/python")
sys.path.append(caminho_modulos)

from medicamentos import inserir_medicamento

inserir_medicamento((
    "Teste 1 no Python", "testee 1", "teste1mg", "test 1", 30,
    18.50, 50.00, 100, None, "2025-11-01", 50
))
