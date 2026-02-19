import pandas as pd
import glob
import os

# ==========================================
# 1️⃣ Encontrar automaticamente os arquivos
# ==========================================

padrao = r"D:\dados\finalWerke\data\focos_br_todos-sats_*\**\*.csv"

caminhos = glob.glob(padrao,recursive=True)

print(f"Arquivos encontrados: {len(caminhos)}")

# Ordenar para garantir ordem cronológica
caminhos.sort()

# ==========================================
# 2️⃣ Ler e unir datasets
# ==========================================

lista_dfs = []

for caminho in caminhos:
    print(f"Lendo: {os.path.basename(caminho)}")