import pandas as pd
#pip install openpyxl  para arquivos do excel

df_vendas = pd.read_excel('./aula_01/vendas_eletronicos.xlsx')
print(df_vendas.head(10))

print('\nMaior Faturamento total: ')
print(df_vendas['Faturamento Total (R$)'].max())

print('\nMenor Faturamento total: ')
print(df_vendas['Faturamento Total (R$)'].min())

print('\nMédia Faturamento: ')
print(df_vendas['Faturamento Total (R$)'].mean())

print('\nTotal Geral: ')
print(df_vendas['Faturamento Total (R$)'].sum())

print('Produtos com Faturamento acima da média: ')|