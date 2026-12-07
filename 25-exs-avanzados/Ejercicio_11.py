## Ejercicio 11 ######### VERSIÓN CON ARRAYS NUMPY ################

import numpy as np

def operacionMatrizV2(M, tipo_op):
    ## Conversión de la matriz M a array numpy
    M = np.array(M)  
    ## Distinción de las diferentes operaciones
    if tipo_op == "rotación":
        # Realizar una rotación de M hacia la derecha
        return np.rot90(M, -1).tolist()
    elif tipo_op == "transponer":
        # Realizar la transposición de M
        return np.transpose(M).tolist()
    elif tipo_op == "inversa":
        # Asegurarse primero de que la matriz M es inversible
        if np.linalg.det(M) == 0:
            raise ValueError("La matriz M no es inversible")
        # Si M es inversible, calcular su inversa
        return np.linalg.inv(M).tolist()
    elif tipo_op == "determinante":
        # Cálculo del determinante de M
        return round(np.linalg.det(M), 2)
    elif tipo_op == "traza":
        # Cálculo de la traza de M
        return np.trace(M)
    else:
        # si la operación solicitada es distinta de las mencionadas 
        # en el ejercicio
        raise ValueError("La operación solicitada no se encuentra")

# Pruebas de verificación
M = [[5, 0], [1, -1]]
print("Rotación de M:", operacionMatrizV2(M, 'rotación'))
print("Transpuesta de M:", operacionMatrizV2(M, 'transponer'))
print("Inversa de M:", operacionMatrizV2(M, 'inversa'))
print("Determinante de M:", operacionMatrizV2(M, 'determinante'))
print("Traza de M:", operacionMatrizV2(M, 'traza'))

#################################################################################
## Ejercicio 11 ############ VERSIÓN CON LISTAS #############################
#################################################################################

def transponer(M):
    """Cálculo de la transpuesta usando una lista por comprensión"""
    return [[M[j][i] for j in range(len(M))] for i in range(len(M))]

def menor(M, i, j):
    """Cálculo del menor de una matriz (útil para el cálculo del determinante)"""
    return [fila[:j] + fila[j+1:] for fila in (M[:i] + M[i+1:])]

def determinante(M):
    """Función recursiva para el cálculo del determinante"""
    if len(M) == 1:
        return M[0][0]
    if len(M) == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    res_det = 0
    for elt in range(len(M)):
        res_det += ((-1) ** elt) * M[0][elt] * determinante(menor(M, 0, elt))
    return res_det

def operacionMatrizV2(M, tipo_op):    
    if tipo_op == "transponer":
        return transponer(M)

    elif tipo_op == "determinante":
        return determinante(M)
        
    elif tipo_op == "inversa":
        valor_det = determinante(M)
        if valor_det == 0:
            raise ValueError("La matriz no es inversible.")
        if len(M) == 2:
            inversa = [[M[1][1]/valor_det, -1*M[0][1]/valor_det],
                       [-1*M[1][0]/valor_det, M[0][0]/valor_det]]
        else:
            ## inicialización de matrices de cofactores
            cofactores = []
            ## cálculo de los cofactores
            for l in range(len(M)):
                cofactorFila = []
                for c in range(len(M)):
                    deter_menor = determinante(menor(M, l, c))
                    cofactorFila.append(((-1)**(l+c)) * deter_menor)
                cofactores.append(cofactorFila)
            ## transposición para obtener la matriz adjunta
            coadjunta = transponer(cofactores)
            ## división por el determinante de cada elemento
            ## de la matriz de cofactores
            for l in range(len(coadjunta)):
                for c in range(len(coadjunta)):
                    coadjunta[l][c] = coadjunta[l][c] / valor_det
            inversa = coadjunta
        
        # Remplacer -0.0 par 0.0
        inversa = [[0.0 if x == -0.0 else x for x in fila] for fila in inversa]
        return inversa
    
    elif tipo_op == "traza":
        return sum(M[i][i] for i in range(len(M)))
    
    elif tipo_op == "rotación":
        return transponer([list(reversed(fila)) for fila in M])

    else: 
        raise ValueError("La operación solicitada no se encuentra.")

# Pruebas de verificación
M = [[5, 0], [1, -1]]
print("Rotación de M:", operacionMatrizV2(M, 'rotación'))
print("Transpuesta de M:", operacionMatrizV2(M, 'transponer'))
print("Inversa de M:", operacionMatrizV2(M, 'inversa'))
print("Determinante de M:", operacionMatrizV2(M, 'determinante'))
print("Traza de M:", operacionMatrizV2(M, 'traza'))