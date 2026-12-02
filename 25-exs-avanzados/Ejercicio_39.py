## Ejercicio 39 ## 

import numpy as np

def dtd(secuencia1, secuencia2):
    longitud_sec1, longitud_sec2 = len(secuencia1), len(secuencia2)
    
    # inicialización de una matriz de tamaño (longitud_sec1 + 1,longitud_sec2 + 1)
    # con infinito
    matriz_dtd = np.full((longitud_sec1 + 1, longitud_sec2 + 1), np.inf)
    # inicializamos el primer elemento de la matriz con 0
    matriz_dtd[0, 0] = 0
    # recorremos todos los índices de filas de la matriz
    for i in range(1, longitud_sec1+1):
        # recorrer todos los índices de columnas de la matriz
        for j in range(1, longitud_sec2+1):
            # cálculo del costo para cada par de elementos
            costo = abs(secuencia1[i-1] - secuencia2[j-1])
            matriz_dtd[i, j] = costo + min(matriz_dtd[i-1, j],    # costo de inserción
                                           matriz_dtd[i, j-1],    # costo de eliminación
                                           matriz_dtd[i-1, j-1])  # costo de correspondencia
    
    # Devolver la distancia DTW
    return matriz_dtd[longitud_sec1, longitud_sec2]

# Ejemplo de uso

## Ejemplo 1
sec_1 = [4,5,9,1,8,3]
sec_2 = [1,2,-1,0,7,9]
distancia_dtd_1 = dtd(sec_1, sec_2)
print(f"La distancia DTD entre sec_1 y sec_2 : {distancia_dtd_1}")

## Ejemplo 2
sec_3 = [-3,0,8,3,1,0,-1,2]
sec_4 = [9,-2,3,1,0,1,2]
distancia_dtd_2 = dtd(sec_3, sec_4)
print(f"La distancia DTD entre sec_3 y sec_4 : {distancia_dtd_2}")