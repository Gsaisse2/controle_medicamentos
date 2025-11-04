import sys
import os

# Caminho absoluto da pasta onde estão os módulos
caminho_modulos = os.path.abspath("../backend/python")
sys.path.append(caminho_modulos)

from estoque import alerta_estoque

# Mostrar medicamentos com estoque <= 10
alerta_estoque(limite=10)
