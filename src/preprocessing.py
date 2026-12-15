import pandas as pd
import os

# ======================================
# 1. EXTRAÇÃO (Extract / Data Ingestion)
# ======================================

df = pd.read_csv("data/sales.csv")

print("----- Diagnóstico inicial -----")
print(df.head(), "\n","-" * 30)
print(df.shape, "\n","-" * 30)
print(df.dtypes, "\n","-" * 30)

# ========================================
# 2. TRANSFORMAÇÃO (Transform / Data prep)
# ========================================

df = df.drop_duplicates()

# Mudando o formato das datas
df["data"] = pd.to_datetime(df["data"], errors="coerce")

# Criando coluna de meses
df["mes"] = df["data"].dt.to_period("M").astype(str)

# Padronizando o texto "status"
df["status"] = df["status"].str.strip().str.lower()

# Calculando as receitas
df["receita"] = round(df["quantidade"] * df["preco_unitario"], 2)

# ====================================
# 3. CARREGAMENTO (Load / Data Export)
# ====================================

os.makedirs("data_processed",exist_ok=True)

df.to_csv("data_processed/sales_clean.csv", index=False)
print("\n[SUCESSO] O dadod limpo foi salvo em 'data_processed/sales_clean.csv'")