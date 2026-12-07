## Ejercicio 12 ##

import numpy as np

def resolucionEcuacionesMatriciales(A, b):
    # hay que verificar si la matriz A es cuadrada
    if A.shape[0] != A.shape[1]:
        # si no es el caso, devolver un mensaje de error
        raise ValueError("La matriz A no es una matriz cuadrada")
    
    # usamos numpy para resolver la ecuación lineal matricial
    # Ax = b
    x = np.linalg.solve(A, b)
    
    return x

# Pruebas de verificación
A = np.array([[-2, 1], [4, 1]])
b = np.array([3, -1])

resolucionEcuacionesMatriciales(A, b)