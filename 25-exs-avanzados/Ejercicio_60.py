## Ejercicio 60 ## 

import pandas as pd
import numpy as np

def FiltrarProductoCategoria(df):
    # Condición de filtrado
    cond = (df['en_stock'] == True) & (df['precio'] <= 300)
    
    # Aplicamos el filtro para mantener solo los productos que
    # están en stock y cuyo precio es menor o igual a 300
    df_filtrado = df[cond]
    
    # Después del filtro, ordenamos por la columna evaluación
    # en orden descendente
    df_ordenado = df_filtrado.sort_values(by='evaluacion', ascending=False)
    
    # Retornar los dos productos con la mejor evaluación
    return df_ordenado.head(2)


# Creación de datos en forma de un diccionario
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

# Uso del diccionario de datos para 
# crear el dataframe
df = pd.DataFrame(datos)
# Llamada a la función
df_tmp = FiltrarProductoCategoria(df)

df_tmp.to_csv("exo60_output.csv", index = False)