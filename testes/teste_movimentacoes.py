import sys
import os

# Caminho absoluto da pasta onde estão os módulos
caminho_modulos = os.path.abspath("../backend/python")
sys.path.append(caminho_modulos)

from movimentacoes import movimentar_estoque

# Entrada de 50 unidades de Paracetamol (id = 1)
movimentar_estoque(1, 'entrada', 50, "Compra nova")

# Saída de 10 unidades de Ibuprofeno (id = 2)
movimentar_estoque(2, 'saida', 10, "Uso diário")

# Tentativa de saída maior que estoque
movimentar_estoque(1, 'saida', 999, "Teste de limite")
