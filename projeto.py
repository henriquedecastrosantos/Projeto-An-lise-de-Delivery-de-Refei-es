




# 1. Importações
import pandas as pd
import numpy as np

# 2. Carregamento dos Dados
# Carregue pedidos.csv
dados_pedidos = pd.read_csv('pedidos.csv')

df_pedidos = pd.DataFrame(dados_pedidos)
# 3. EDA
# Explore os dados

print(f'Head Pedidos\n{df_pedidos.head()}')

print(f'Tail Pedidos\n{df_pedidos.tail()}')
print('Info Pedidos')
df_pedidos.info()
print()
print(f'Describe Pedidos\n{df_pedidos.describe}')
print()
# 4. Feature Engineering
# Crie novas colunas

df_pedidos['Receita_Item'] = df_pedidos['Preco_Unitario'] * df_pedidos['Quantidade']
print(df_pedidos.head())

# 5. Tratamento de Dados
# Lide com valores ausentes
df_media = df_pedidos.copy()

df_media['Quantidade'] = df_media['Quantidade'].fillna(df_media['Quantidade'].mean())
print(df_media.head())


df_drop_linhas = df_media.dropna()
print()
df_drop_linhas.info()

# 6. Agregações
# Analise por item
dados_por_item = df_drop_linhas.groupby('Item')['Receita_Item'].sum()
print(f'Dados por item\n {dados_por_item.head()}')

total_itens_vendidos = df_drop_linhas.groupby('Item')['Quantidade'].sum()
print(f'Total de itens vendidos\n {total_itens_vendidos.head()}')

top_vendidos = total_itens_vendidos.sort_values(ascending=False)
print(f'\nTop 5 itens vendidos:\n{top_vendidos.head()}')

maiores_receitas = dados_por_item.sort_values(ascending=False)
print(f'\nTop 5 que mais geraram receita:\n{maiores_receitas.head()}')

# 7. Análise Temporal
# Analise por período
df_drop_linhas['Data'] = pd.to_datetime(df_drop_linhas['Data'])
print()
df_drop_linhas.info()

df_drop_linhas['Mes_do_Pedido'] = df_drop_linhas['Data'].dt.month
print(f'\n{df_drop_linhas.head()}')

df_analise = df_drop_linhas.copy()

receita_por_mes = df_analise.groupby('Mes_do_Pedido')['Receita_Item'].sum().reset_index()
print(f'\n{receita_por_mes.head()}')

receita_ao_longo_do_ano = receita_por_mes.sort_values(by='Mes_do_Pedido',ascending=True)

print(f'\nEvolução ao longo do ano:\n{receita_ao_longo_do_ano.head(12)}')

# 8. Merge
# Integre com cardápio
df_cardapio = pd.DataFrame(pd.read_csv('cardapio.csv'))
print(f'\nHead Cardapio:\n{df_cardapio.head()}')

merge_pedidos = pd.merge(df_analise, df_cardapio, on='Item', how='inner')
print(f'\nInner Join:\n{merge_pedidos}')

merge_pedidos['Receita_Total'] = merge_pedidos['Preco_Base']*merge_pedidos['Quantidade']

receita_por_categoria = merge_pedidos.groupby('Categoria')['Receita_Total'].sum().reset_index()

print(f'\nReceita por categoria:\n{receita_por_categoria}')

top_receita_por_categoria = receita_por_categoria.sort_values(by='Receita_Total',ascending=False)

print(f'\nTop Receitas por Categoria:\n{top_receita_por_categoria}')
# 9. Filtros
# Aplique filtros específicos

df_query = merge_pedidos.query('Categoria == "Salgados" and Quantidade > 10')

print(f'\nQuery: Pedidos de Salgados com quantidade > 10:\n{df_query}')


# 10. KPIs
# Calcule indicadores

receita_total = receita_por_mes['Receita_Item'].sum()
print(f'\nReceita Total por item:\n{receita_total}')

itens_vendidos_todo = total_itens_vendidos.sum()
print(f'\nTotal de itens vendidos:\n{itens_vendidos_todo}')

ticket_medio = receita_por_mes['Receita_Item'].sum() / merge_pedidos['ID_Pedido'].count()
print(f'\nTicket médio:\n{ticket_medio}')

# EXTRA - PERCENTIS
Total_Preco_Unitario = merge_pedidos['Preco_Unitario'].sum()
Q1_Preco = np.percentile(merge_pedidos['Preco_Unitario'], 25)
Q2_Preco = np.percentile(merge_pedidos['Preco_Unitario'], 50)
Q3_Preco = np.percentile(merge_pedidos['Preco_Unitario'], 75)
print(f'Q1 Preco Unitario = {Q1_Preco}')
print(f'Q2 Preco Unitario = {Q2_Preco}')
print(f'Q3 Preco Unitario = {Q3_Preco}')

Q1_Quantidade = np.percentile(merge_pedidos['Quantidade'], 25)
Q2_Quantidade = np.percentile(merge_pedidos['Quantidade'], 50)
Q3_Quantidade = np.percentile(merge_pedidos['Quantidade'], 75)
print(f'Q1 Quantidade = {Q1_Quantidade}')
print(f'Q2 Quantidade = {Q2_Quantidade}')
print(f'Q3 Quantidade = {Q3_Quantidade}')