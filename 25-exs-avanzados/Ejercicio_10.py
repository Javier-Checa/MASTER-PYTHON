## Ejercicio 10 ## VERSIÓN CON ARREGLOS NUMPY

import numpy as np

def operacionMatriz(M1, M2, tipo_op):
    # Conversión de las listas en arreglos numpy
    M1, M2 = np.array(M1), np.array(M2)
    
    # Asegurarse de la coherencia de los tamaños de las dos matrices:
    # Para el caso de la suma o la resta
    if tipo_op in ['suma', 'sustracción']:
        # las matrices deben tener el mismo tamaño
        if M1.shape != M2.shape:
            # si no, mostrar un mensaje de error
            raise ValueError(f"Las matrices M1 y M2 deben tener el mismo tamaño para la operación {tipo_op}")
    # Para el caso de la multiplicación
    elif tipo_op == 'multiplicación':
        # debe cumplirse que: número de columnas de M1 = número de filas de M2
        if M1.shape[1] != M2.shape[0]:
            raise ValueError(f"El número de columnas de M1 debe ser igual al número de filas de M2 para la operación {tipo_op}")

    # Distinción de las diferentes operaciones
    if tipo_op == 'suma':
        return M1 + M2
    elif tipo_op == 'sustracción':
        return M1 - M2
    elif tipo_op == 'multiplicación':
        ## producto matricial
        return M1 @ M2
    else:
        ## si la operación solicitada es diferente de +, -, y x
        raise ValueError("La operación solicitada no se encuentra.")

# Pruebas de verificación
M1 = [[3, 0], [1, 2]]
M2 = [[-1, 2], [0, 1]]
M3 = [[0,1]]

try:
    print("M1 + M2 = ", operacionMatriz(M1, M2, 'suma'))
    print("M1 - M2 = ", operacionMatriz(M1, M2, 'sustracción'))
    print("M1 x M2 = ", operacionMatriz(M1, M2, 'multiplicación'))
    print("M1 + M3 = ", operacionMatriz(M1, M3, 'suma'))
except ValueError as e:
    print(e)


###########################################################################################
## Ejercicio 10 ####### VERSIÓN CON LISTAS ###############################################
###########################################################################################

def operacionMatriz(M1, M2, tipo_op):
    # Verificar las dimensiones
    if tipo_op in ['suma', 'sustracción']:
        if not (len(M1) == len(M2) and all(len(fila1) == len(fila2) for fila1, fila2 in zip(M1, M2))):
            raise ValueError(f"Las matrices M1 y M2 deben tener el mismo tamaño para la operación {tipo_op}")
    elif tipo_op == 'multiplicación':
        if not all(len(M1[0]) == len(fila) for fila in M2):
            raise ValueError(f"El número de columnas de M1 debe ser igual al número de filas de M2 para la operación {tipo_op}.")

    # Distinción de las diferentes operaciones
    if tipo_op == 'suma':
        ## para la suma, basta con sumar los elementos que tienen los mismos índices
        ## en las matrices M1 y M2
        return [[M1[i][j] + M2[i][j] for j in range(len(M1[0]))] for i in range(len(M1))]
    elif tipo_op == 'sustracción':
        ## para la resta, basta con restar los elementos que tienen los mismos índices
        ## en las matrices M1 y M2
        return [[M1[i][j] - M2[i][j] for j in range(len(M1[0]))] for i in range(len(M1))]
    elif tipo_op == 'multiplicación':
        # inicializar una lista vacía que contendrá
        # el resultado de la multiplicación de M1 x M2
        resultado_mult = []
        for i in range(len(M1)):
            ## para cada fila de M1
            resultado_mult.append([])
            for j in range(len(M2[0])):
                suma_producto = 0
                for k in range(len(M2)):
                    ## multiplicar los elementos de la i-ésima fila de M1 con
                    ## la j-ésima columna de M2
                    suma_producto += M1[i][k] * M2[k][j]
                ## añadir este elemento en la última sublista de
                ## la variable resultado_mult
                resultado_mult[-1].append(suma_producto)
        return resultado_mult
    else:
        ## si la operación solicitada es diferente de +, -, y x
        raise ValueError("La operación solicitada no se encuentra.")

# Pruebas de verificación
M1 = [[3, 0], [1, 2]]
M2 = [[-1, 2], [0, 1]]
M3 = [[0,1]]

try:
    print("M1 + M2 = ", operacionMatriz(M1, M2, 'suma'))
    print("M1 - M2 = ", operacionMatriz(M1, M2, 'sustracción'))
    print("M1 x M2 = ", operacionMatriz(M1, M2, 'multiplicación'))
    print("M1 + M3 = ", operacionMatriz(M1, M3, 'suma'))
except ValueError as e:
    print(e)