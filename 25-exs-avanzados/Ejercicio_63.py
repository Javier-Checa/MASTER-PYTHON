## Ejercicio 63 ## 

# Importación de módulos
import pandas as pd
import numpy as np
# Módulo matplotlib para trazar gráficos
import matplotlib.pyplot as plt

# Generamos las fechas diariamente desde el 1 de enero de 2024
# hasta el 31 de marzo de 2024 en formato 'YYYY-MM-DD'
fechas = pd.date_range(start='2024-01-01', end='2024-03-31')

# Generamos las ventas correspondientes a cada día
# este comando asegura que las ventas generadas
# aleatoriamente sean idénticas en cada ejecución del script
np.random.seed(0) 
datos_ventas = np.random.randint(0, 10000, size=len(fechas))

# Almacenamos los datos en un dataframe
ventas_df = pd.DataFrame({'Fechas': fechas, 'Ventas': datos_ventas})

# Re-muestreo a una frecuencia mensual 
# luego calculamos los diferentes indicadores estadísticos
re_muestreo_df = ventas_df.set_index('Fechas').resample('M').agg({
    'Ventas': ['mean', 'median', 'std']
})
re_muestreo_df.columns = ['Media', 'Mediana', 'Desviación estándar']

# Mostramos el dataframe resultante si es necesario
print(re_muestreo_df)

# Fijamos el tamaño de la figura a mostrar
plt.figure(figsize=(14, 8))
# Trazamos las tres curvas, donde cada curva corresponde a un indicador estadístico
plt.plot(re_muestreo_df.index, re_muestreo_df['Media'], label='Media')
plt.plot(re_muestreo_df.index, re_muestreo_df['Mediana'], label='Mediana')
plt.plot(re_muestreo_df.index, re_muestreo_df['Desviación estándar'], label='Desviación estándar')

# Configuramos el eje de las abscisas X para mostrar solo los meses
plt.gca().set_xticks(re_muestreo_df.index)
plt.gca().set_xticklabels(re_muestreo_df.index.strftime('%Y-%m'))

# Añadimos un título al gráfico
plt.title("Evolución de los indicadores estadísticos por mes")
# Etiquetado de los ejes
plt.xlabel("Fecha")
plt.ylabel("Ventas en euros")
plt.legend()
# Mostramos una cuadrícula
plt.grid(True)
plt.show()