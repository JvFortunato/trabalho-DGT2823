import pandas as pd
import numpy as np

ler = pd.read_csv('dados.csv', sep=';', engine='python', encoding='utf-8')
print(ler.info())
print(ler.head(10))
print(ler.tail(10))

ler_tratado = ler.copy()

ler_tratado['Calories'] = ler_tratado['Calories'].fillna(0)
print(ler_tratado)

ler_tratado['Date'] = ler_tratado['Date'].fillna('1900/01/01')
print(ler_tratado)

ler_tratado['Date'] = ler_tratado['Date'].replace('1900/01/01', np.nan)

ler_tratado['Date'] = ler_tratado['Date'].replace('20201226', "'2020/12/26'")

ler_tratado['Date'] = pd.to_datetime(ler_tratado['Date'], format="'%Y/%m/%d'")
print(ler_tratado)

ler_tratado = ler_tratado.dropna(subset=['Date'])
print(ler_tratado)