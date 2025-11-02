import sys
import os

# Caminho do backend
caminho_backend = os.path.abspath("../backend/python")
sys.path.append(caminho_backend)

from log_medicamentos import listar_log_medicamentos

listar_log_medicamentos()
