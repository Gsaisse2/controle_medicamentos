import sys
import os

# Caminho absoluto da pasta onde estão os módulos
caminho_modulos = os.path.abspath("../backend/python")
sys.path.append(caminho_modulos)

from consultas import listar_historico_tabulado


listar_historico_tabulado()

