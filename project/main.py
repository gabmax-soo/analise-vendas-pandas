import pandas as pd 
from pathlib import Path
import matplotlib.pyplot as plt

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

devolucao_por_loja =  df.groupby('Id Loja')["Qtd. Devolvida"].sum()
vendas_por_loja = df.groupby('Id Loja')["Qtd. Vendida"].sum()

taxa_por_loja = (devolucao_por_loja / vendas_por_loja)

taxa_devolucao = taxa_por_loja.sort_values(ascending=False).head(5)

print('---Top 5 Lojas com maior Taxa de devolução---')
print(taxa_devolucao)

cliente_vip = df.groupby('Id Cliente')["Faturamento liquido"].sum().sort_values(ascending=False).head(1)

print('---Cliente que mais gerou receita em 2022---')
print(cliente_vip)

df['Mes'] = df['Data Venda'].dt.month

mes_com_maior_faturamento = df.groupby('Mes')['Faturamento liquido'].sum().sort_values(ascending=False).head(1)

print('---Mês com maior faturamento de 2022---')
print(mes_com_maior_faturamento)

caminho_exportacao = pasta_do_script/'Base_Vendas_Tratada.xlsx'

df.to_excel(caminho_exportacao, index=False)

# 1. Agrupamos o faturamento por todos os meses do ano (repare que tiramos o .head() e o sort_values para manter a ordem de 1 a 12)
faturamento_por_mes = df.groupby('Mes')['Faturamento liquido'].sum()

# 2. Chamamos o método .plot() direto na variável agrupada
# kind='bar' cria o gráfico de barras, figsize ajusta a largura e altura da janela
faturamento_por_mes.plot(kind='bar', color='royalblue', figsize=(10, 6))

# 3. Deixando o gráfico com cara de profissional (títulos e rótulos)
plt.title('Faturamento Líquido por Mês - 2022', fontsize=14)
plt.xlabel('Mês do Ano', fontsize=12)
plt.ylabel('Faturamento (R$)', fontsize=12)
plt.xticks(rotation=0) # Mantém os números dos meses retos na horizontal

# 4. Comando final que abre a janela do Windows exibindo o gráfico
plt.show()

# 1. Definimos o caminho do arquivo JSON
caminho_json = pasta_do_script / 'top_produtos.json'

# 2. Preparamos e exportamos os dados
# O reset_index() é crucial aqui para transformar o 'Id Produto' de volta em uma coluna normal,
# permitindo que ele vire uma chave nomeada dentro do objeto JSON.
top_3_produtos.reset_index().to_json(caminho_json, orient='records', force_ascii=False)

print(f' Arquivo JSON gerado com sucesso em: {caminho_json}')