## Ejercicio 61 ## 

import pandas as pd
import numpy as np

# Creación de datos en forma de un diccionario
datos = {
    'producto_ref': ['JC001', 'TS002', 'VH003', 'BC004', 'CC005', 'S006', 'FS007', 'C008', 'CS009', 'PL010'],
    'nombre_producto': ['Jean Clásico', 'Camiseta', 'Chaqueta Invierno', 'Botas de Cuero', 'Calcetines Algodón', 
                        'Short', 'Pañuelo de Seda', 'Gorra', 'Zapatillas Deportivas', 'Suéter de Lana'],
    'fact_ano_anterior': [49500, 45020, 30900, 20000, np.nan, 10000, 25000, 18000, 22000, 16000],
    'fact_ano_actual': [51000, 48500, 32040, np.nan, 15000, 12000, 30000, np.nan, 24000, 17000],
    'cant_vendida_ano_actual': [4500, 5000, 4000, 3500, 2100, np.nan, 3500, 2500, np.nan, 1800],
    'evaluacion': ['excelente', 'excelente', 'media', 'mala', 'buena', 'media', 'excelente', np.nan, 'mala', np.nan]
}

# Creación del DataFrame a partir del diccionario de datos
df = pd.DataFrame(datos)

# Reemplazamos los valores faltantes del cifra de ventas del año anterior y 
# del año actual, así como de la cantidad vendida, por el promedio de los valores
df['fact_ano_anterior'].fillna(round(df['fact_ano_anterior'].mean(),2), inplace=True)
df['fact_ano_actual'].fillna(round(df['fact_ano_actual'].mean(),2), inplace=True)
df['cant_vendida_ano_actual'].fillna(round(df['cant_vendida_ano_actual'].mean(),2), inplace=True)

# Reemplazamos los valores faltantes de la columna "evaluacion" por la evaluación 
# más frecuente usando el indicador estadístico "moda"
df['evaluacion'].fillna(df['evaluacion'].mode()[0], inplace=True)

# Agregamos la columna 'precio_ano_actual' 
# Por definición: precio = (Suma del CA) / (Suma de las Cantidades Vendidas)
df['precio_ano_actual'] = round(df['fact_ano_actual'] / df['cant_vendida_ano_actual'],2)

# Mostramos el dataframe después de la limpieza
df.head(10)