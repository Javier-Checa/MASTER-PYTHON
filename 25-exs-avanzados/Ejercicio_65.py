## Ejercicio 65 ##  

import pandas as pd
import numpy as np

# Almacenamiento de los datos de la tabla 6 en un diccionario
datos = {
    'cliente_ref': [256974, 217869, 354785, 277369, 512879, 147798, 411039, 310000, 136987, 220998],
    'edad': [27, 31, 57, 36, 30, 62, 24, 19, 51, 48],
    'sexo': ['Masculino', 'Femenino', 'Masculino', 'Femenino', 'Masculino', 'Masculino', 'Femenino', 'Masculino', 'Femenino', 'Femenino'],
    'ciudad': ['París', 'Lille', 'Lille', 'Marsella', 'Burdeos', 'París', 'Estrasburgo', 'Metz', 'Lyon', 'París'],
    'monto_ultima_compra': [310.5, 115, 68, 225, 95, 410, 143.75, 19.20, 300.00, 15020],
    'categoria_compra': ['Electrónica', 'Artículos domésticos', 'Moda', 'Electrónica', 'Artículos domésticos', 
                         'Moda', 'Electrónica', 'Artículos domésticos', 'Electrónica', 'Moda']
}

# Creación del dataframe que contendrá los datos de la tabla 6
# usando el diccionario de datos
df = pd.DataFrame(datos)

# 1ª Tarea:
# Implementación del Método del rango intercuartil (IQR) para
# detectar anomalías
Q1 = df['monto_ultima_compra'].quantile(0.25)  # 1er cuartil
Q3 = df['monto_ultima_compra'].quantile(0.75)  # 3er cuartil
IQR = Q3 - Q1  # rango intercuartil
# Extracción de las filas que representan anomalías
anomalías = df[(df['monto_ultima_compra'] < (Q1 - 1.5 * IQR)) | (df['monto_ultima_compra'] > (Q3 + 1.5 * IQR))]
# Eliminamos de nuestro dataframe inicial
# las filas que representan anomalías
df_sin_anomalías = df[~df.index.isin(anomalías.index)]

# 2ª Tarea:
# Normalizamos la columna “monto_ultima_compra” utilizando la normalización Z-score del módulo scipy
# Cálculo de la media
media_monto = df_sin_anomalías['monto_ultima_compra'].mean()
# Cálculo de la desviación estándar
std_monto = df_sin_anomalías['monto_ultima_compra'].std()
# Aplicación de la fórmula Z-score
df_sin_anomalías['norm_monto_ultima_compra'] = round((df_sin_anomalías['monto_ultima_compra'] - media_monto) / std_monto, 2)

# 3ª Tarea: 
# Codificamos las columnas categóricas “sexo” y “categoria_compra” 
# en columnas numéricas utilizando el método de codificación one-hot
df_sin_anomalías = pd.get_dummies(df_sin_anomalías, columns=['sexo'])
df_sin_anomalías = pd.get_dummies(df_sin_anomalías, columns=['categoria_compra'])

# Mostramos el dataframe después de aplicar las 
# diferentes operaciones
df_sin_anomalías.head(20)