import pandas as pd

imprimir = pd.read_csv('dados.csv', sep=';', engine='python', encoding='utf-8')
print(imprimir)

subconjunto = imprimir[['Date', 'Pulse', 'Calories']]
print(subconjunto)

pd.set_option('display.max_rows', 9999)
print(imprimir.to_string())

print(imprimir.head(10))
print(imprimir.tail(10))

print(imprimir.info())