import pandas as pd

# 1. Ler os dados brutos
df = pd.read_csv("sales.csv")

# 2. Converter a coluna de data para o tipo datetime
df["order_date"] = pd.to_datetime(df["order_date"])

# 3. Padronizar o status (tudo minúsculo e com acento correto)
df["status"] = (
    df["status"]
    .str.strip()
    .str.lower()
    .replace({"concluido": "concluído"})
)

# 4. Remover linhas duplicadas (vai remover o pedido 1003 repetido)
df = df.drop_duplicates()

# 5. Criar a coluna de receita (quantidade * preço unitário)
df["revenue"] = df["quantity"] * df["unit_price"]

# 6. Salvar o arquivo limpo com ';' como separador e ',' como decimal
df.to_csv("sales_clean.csv", sep=";", decimal=",", index=False, encoding="utf-8")

print("Arquivo sales_clean.csv gerado com sucesso!")
print(df.head())
