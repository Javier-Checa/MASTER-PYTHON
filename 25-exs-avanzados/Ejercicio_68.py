## Ejercicio 68 ## 

import numpy as np

# Este comando asegura que los valores de temperatura
# generados aleatoriamente sean idénticos en cada ejecución del programa
np.random.seed(0) 
# Generamos aleatoriamente los datos de temperaturas tridimensionales (Días, Longitud, Latitud)
# Los valores de temperatura varían entre 0 y 30 grados Celsius.
datos_temperaturas = np.random.rand(365, 150, 180) * 30  

# Mostramos el tamaño del arreglo antes de la transformación
print(f"El tamaño del arreglo de datos antes de la transformación: {datos_temperaturas.shape}")

# Almacenamos en una lista el número de días por mes
dias_por_mes = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

# Creamos un arreglo Numpy para almacenar los índices de inicio
# para cada mes
indice_inicio_nuevo_mes = np.cumsum([0] + dias_por_mes[:-1])

# Redimensionamos el arreglo de datos a un arreglo bidimensional (Meses, Temperaturas medias)
media_temp_por_mes = np.array([
                                    np.mean(datos_temperaturas[idx_inicio:idx_inicio + dias], axis=(0, 1, 2))
                                    for idx_inicio, dias in zip(indice_inicio_nuevo_mes, dias_por_mes)
                                 ])

# Mostramos el tamaño del arreglo después de la transformación
print(f"El tamaño del arreglo de datos después de la transformación: {media_temp_por_mes.shape}")

# Mostramos el arreglo después de la transformación
print("Los valores de temperatura media por mes:")
print(media_temp_por_mes)