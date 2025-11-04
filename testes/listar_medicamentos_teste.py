import sys
import os

# Caminho do backend
caminho_modulos = os.path.abspath("../backend/python")
sys.path.append(caminho_modulos)

from consultas import listar_medicamentos

print("\n=== TODOS OS MEDICAMENTOS ===")
listar_medicamentos()

print("\n=== FILTRO POR NOME ===")
listar_medicamentos(nome="Paracetamol")

print("\n=== FILTRO POR LABORATÓRIO ===")
listar_medicamentos(laboratorio="EMS")

print("\n=== FILTRO COMBINADO ===")
listar_medicamentos(nome="Ibuprofeno", dosagem="600mg")
