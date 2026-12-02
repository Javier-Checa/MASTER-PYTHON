## Ejercicio 67 ## 

import numpy as np

# Este comando asegura que los valores de los píxeles
# generados aleatoriamente sean idénticos en cada ejecución del programa
np.random.seed(0)
# Generamos los valores de los píxeles entre 0 y 255 inclusive
# La imagen es una matriz de 4 filas y 5 columnas
img_original = np.random.randint(0, 256, size=(4, 5))

# Normalizamos la imagen para que todos los valores estén entre
# 0 y 1
img_normalizada = img_original / 255.0

# Aplicamos la siguiente transformación: log(1 / (1 + valor original))
img_transformada = np.log(1 / (1 + img_normalizada))
print("Imagen antes de aplicar las transformaciones:")
print(img_original)
print("\nImagen después de aplicar las transformaciones:")
print(img_transformada)