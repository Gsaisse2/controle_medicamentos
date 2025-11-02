import sys
import os

# Caminho absoluto da pasta onde estão os módulos
caminho_modulos = os.path.abspath("../backend/python")
sys.path.append(caminho_modulos)

from buscar_medicamentos import buscar_medicamentos

# Buscar todos os medicamentos
buscar_medicamentos()

# Buscar por nome
buscar_medicamentos(nome="Paracetamol")

# Buscar por laboratório
buscar_medicamentos(laboratorio="EMS")

# Buscar por faixa de preço
buscar_medicamentos(preco_min=10, preco_max=20)
