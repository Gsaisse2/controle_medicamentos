import sys
import os
# Caminho absoluto da pasta onde estão os módulos
caminho_modulos = os.path.abspath("../backend/old")
sys.path.append(caminho_modulos)

from historico import listar_historico

# Mostra histórico do Paracetamol (id = 1)
listar_historico(1)

# Mostra histórico do Ibuprofeno (id = 2)
listar_historico(2)
