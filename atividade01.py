import pandas as pd

estoque = [
    25, 48, 12, 35, 60,
    18, 42, 15, 75, 30,
    55, 20, 90, 10, 38,
    65, 45, 28, 80, 50,
    32, 70, 15, 95, 40,
    22, 58, 50, 100, 18,
    45, 62, 25, 85, 30,
    55, 12, 75, 42, 68,
    20, 90, 35, 48, 110,
    15, 52, 28, 72, 40
]

# #converte para series
serie_estoque = pd.Series(estoque)
print(serie_estoque)

print('\nindices especificos: ')
print(serie_estoque[8])

print('\nDo 20 até o 30 impresso: ')
print(serie_estoque[20:30])

print('\nImprimindo 3, 7 e 15: ')
print(serie_estoque[[3, 7, 15]])

print('Acrescentar 10 em todos')
serie_estoque = serie_estoque + 10
print(serie_estoque)

print('Diminua 5 em todos')
serie_estoque = serie_estoque - 5
print(serie_estoque)

print('\nProdutos com estoque acima de 50:')
print(serie_estoque[serie_estoque > 50])

print('\nProdutos com 30 unidades:')
print(serie_estoque[serie_estoque == 30])


