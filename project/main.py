import pandas as pd 
from pathlib import Path

pasta_do_script = Path(__file__).parent

caminho_arquivo = pasta_do_script/'Base Vendas - 2022.xlsx'


df = pd.read_excel(caminho_arquivo)

#print('-----Primeiras 5 linhas-----')
#print(df.head(5))

#print(df.info())

# 1. Por garantia, transformamos tudo em texto (string) primeiro
df["Preco Unitario"] = df["Preco Unitario"].astype(str)

# 2. Removemos os pontos (que no Brasil são separadores de milhar ou erros como esse do '2278.,8')
df["Preco Unitario"] = df["Preco Unitario"].str.replace(".", "", regex=False)

# 3. Trocamos as vírgulas pelos pontos (para o Python entender que são as casas decimais)
df["Preco Unitario"] = df["Preco Unitario"].str.replace(",", ".", regex=False)

# 4. Agora sim, com os números limpos (ex: '2278.8'), convertemos para float
df["Preco Unitario"] = df["Preco Unitario"].astype(float)

df["Faturamento liquido"] = (df["Qtd. Vendida"] - df["Qtd. Devolvida"]) * df["Preco Unitario"]

faturamento_liquido = df["Faturamento liquido"].sum()

print(f'Quanto foi o faturamento liquido deste ano?  R$ {faturamento_liquido:.2f}')

top_3_produtos = df.groupby('Id Produto')["Qtd. Vendida"].sum().sort_values(ascending=False).head(3)

print('---Top 3 produtos mais vendidos---')
print(top_3_produtos)



