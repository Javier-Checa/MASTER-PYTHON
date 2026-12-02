## Ejercicio 69 ## 

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# Este comando asegura que los valores generados aleatoriamente
# sean idénticos en cada ejecución del programa
np.random.seed(0)
# Definición de los parámetros que serán utilizados en la generación
# aleatoria de datos a partir de una distribución normal
dias_trading = 252  # Número de días de trading
media_precio_accion = 0.001  # La variación diaria promedio del precio de la acción (0.1%)
desviacion_precio_accion = 0.02  # La desviación estándar de la variación diaria del precio de la acción (2%)
variaciones_diarias = np.random.normal(media_precio_accion, desviacion_precio_accion, dias_trading)

# Suponemos que el precio inicial de la acción es de 80 euros.
precio_inicial = 80

# Calculamos el precio de cierre de las acciones
precio_cierre_accion = precio_inicial * np.cumprod(1 + variaciones_diarias)

# Almacenamos estos datos en un dataframe pandas
df = pd.DataFrame(precio_cierre_accion, columns=['precio_cierre_accion'])

# Calculamos la media móvil del precio de cierre de la acción en 30 días
df['media_movil_30d'] = df['precio_cierre_accion'].rolling(window=30).mean()

# Calculamos la desviación estándar móvil del precio de cierre de la acción en 30 días (volatilidad)
df['desviacion_estandar_movil_30d'] = df['precio_cierre_accion'].rolling(window=30).std()

print(df)

# Trazado del gráfico
plt.figure(figsize=(14, 7))
plt.plot(df['precio_cierre_accion'], label='Precio Cierre Acción')
plt.plot(df['media_movil_30d'], label='Media Móvil 30D', linewidth=2)
plt.plot(df['desviacion_estandar_movil_30d'], label='Desviación Estándar Móvil 30D', linewidth=2)
plt.legend(loc='best')
plt.show()