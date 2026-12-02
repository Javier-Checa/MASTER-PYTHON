## Ejercicio 66 ## 

# Importación de módulos
import pandas as pd
import numpy as np

# Generamos las fechas diariamente desde el 1 de enero de 2024 
# hasta el 31 de marzo de 2024 en formato 'YYYY-MM-DD'
fechas = pd.date_range(start='2024-01-01', end='2024-03-31')

# Generamos las ventas correspondientes a cada día este comando asegura que
# las ventas generadas sean idénticas en cada ejecución del script
np.random.seed(0)
datos_ventas = np.random.randint(0, 10000, size=len(fechas))

# Almacenamos los datos en un dataframe
ventas_df = pd.DataFrame({'Fechas': fechas, 'Ventas': datos_ventas})

# Adición de una nueva columna en formato YYYY-MM
ventas_df['Ano_mes'] = ventas_df['Fechas'].dt.to_period('M')

# Uso de la tabla dinámica para calcular diferentes indicadores estadísticos
pivot_df = ventas_df.pivot_table(index='Ano_mes', values='Ventas', aggfunc=['mean', 'median', 'std'])

# Renombrado de columnas para mayor claridad
pivot_df.columns = ['Media_Ventas', 'Mediana_Ventas', 'Desviacion_estandar_Ventas']

# Mostramos el resultado final
pivot_df.head()