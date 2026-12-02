## Ejercicio 64 ## 

import pandas as pd
import numpy as np

# Almacenamiento de los datos de la tabla 1 en un diccionario
datos = {
            'nombre_producto': ['Portátil', 'Smartphone', 'Auriculares', 'Cámara', 'Impresora', 
                                'Pantalla', 'Teclado', 'Ratón', 'Reloj inteligente', 'Tableta'],
            'categoria': ['Computadoras', 'Electrónica', 'Accesorios', 'Fotografía', 'Suministros de oficina', 
                          'Electrónica', 'Accesorios', 'Accesorios', 'Electrónica', 'Computadoras'],
            'precio': [799.99, 569.99, np.nan, 399.99, 129.99, 179, 49.99, 29.99, 168.97, 274.99],
            'evaluacion': [4.2, 4.7, 3.9, 4.9, 2.5, np.nan, 4.0, 3.8, 4.6, 4.4],
            'en_stock': [True, True, False, True, True, False, True, True, False, True],
            'cantidad_stock': [17, 59, 0, 12, 5, 0, 30, 20, 0, 49],
            'peso': [2.5, 0.3, 0.25, 1.1, 6.0, 4.5, 0.8, 0.2, 0.1, 0.5]
          }

# Creación de un dataframe a partir del diccionario
df = pd.DataFrame(datos)

# Creación de un dataframe de multi-índice con dos niveles de índice
# 1er nivel: columna categoría; 2º nivel: columna nombre_producto
df.set_index(['categoria', 'nombre_producto'], inplace=True)

# Ordenar el dataframe por índice
df.sort_index(inplace=True)

# Calculamos el costo total de cada producto
df['costo_total'] = df['precio'] * df['cantidad_stock']

# Agrupamos los datos por categoría luego
# calculamos la suma del costo de cada producto
# así como el promedio de los precios
df_agrupado = df.groupby('categoria').agg({
    'costo_total': 'sum',
    'precio': 'mean'
}).rename(columns={'precio': 'precio_medio'})  # renombramos la columna para mayor claridad

# Mostramos los resultados
print("DataFrame multi-índice antes de aplicar las operaciones:")
print(df.head(20))

print("\nDataFrame multi-índice después de aplicar las operaciones:")
print(df_agrupado.head())