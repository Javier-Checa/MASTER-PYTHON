## Ejercicio 72 ## 

import pandas as pd
import numpy as np

df = pd.DataFrame(np.arange(30).reshape(5, -1))

## Pregunta 1)
def intercambiar_filas(df, idx1, idx2):
    """Función que permite intercambiar dos filas"""
    fila1, fila2 = df.iloc[idx1, :].copy(), df.iloc[idx2, :].copy()
    df.iloc[idx1, :], df.iloc[idx2, :] = fila2, fila1
    return df

print("-------P1-------")
print(intercambiar_filas(df, 2, 3))

## Pregunta 2)
df_invertido = df.iloc[::-1].reset_index(drop=True)
print("-------P2-------")
print(df_invertido)

## Pregunta 3)
df_copia = df.copy()
df_copia['suma_filas'] = df_copia.sum(axis=1)
print("-------P3-------")
print(df_copia)