## Ejercicio 50 ## 

def suma_maxima_subsecuencia(L):
    
    if not all(isinstance(x, (int, float)) for x in L):
        raise TypeError("La lista proporcionada como parámetro debe contener solo números.")
    # si la lista está vacía 
    if not L:
        # entonces la secuencia es una lista vacía
        # y su suma es igual a 0
        return 0, []
    
    # Inicializamos las variables
    # índice de inicio y fin de la subsecuencia 
    # encontrada
    idx_inicio, idx_fin = 0, 0
    # la variable que contendrá la mayor 
    # suma encontrada en L
    suma_max_encontrada = L[0]
    # la variable que contendrá la suma 
    # máxima actual 
    suma_max_actual = L[0]
    # Índice de inicio de una nueva secuencia
    # potencialmente candidata
    idx_inicio_nueva_sec = 0
    # recorremos la lista L desde el índice 1
    for i in range(1, len(L)):
        # verificamos si el elemento actual es mayor
        # que la suma de la subsecuencia actual + L[i]
        if L[i] > suma_max_actual + L[i]:
            # si es el caso, esto significa que es ventajoso
            # comenzar desde el elemento L[i] en lugar de añadir
            # L[i] a suma_max_actual
            suma_max_actual = L[i]
            # luego modificamos la variable idx_inicio_nueva_sec 
            # ya que potencialmente la subsecuencia candidata
            # comenzará en el índice i
            idx_inicio_nueva_sec = i
        # De lo contrario
        else:
            # simplemente añadimos el elemento actual a la suma
            # de la subsecuencia actual
            suma_max_actual += L[i]

        # si la suma máxima de la subsecuencia actual es mayor
        # que la suma máxima encontrada anteriormente
        if suma_max_actual > suma_max_encontrada:
            # modificamos la suma máxima encontrada
            suma_max_encontrada = suma_max_actual
            # modificamos el índice de inicio de la secuencia que estamos buscando
            idx_inicio = idx_inicio_nueva_sec
            # modificamos el índice de fin de la secuencia que estamos buscando
            idx_fin = i
    
    return L[idx_inicio:idx_fin+1], suma_max_encontrada

# Ejemplo de uso
L1 = [9 , 2 , -6 , -1 , 1 , -3 , -1] 
sub_sec_max1, suma_max1 = suma_maxima_subsecuencia(L1)
print("Suma máxima encontrada en L1: ", suma_max1)
print("La subsecuencia correspondiente:", sub_sec_max1)
print("\n")

L2 = [0 , 4 , 1 , -3 , 2 , 8 , -1] 
sub_sec_max2, suma_max2 = suma_maxima_subsecuencia(L2)
print("Suma máxima encontrada en L2: ", suma_max2)
print("La subsecuencia correspondiente:", sub_sec_max2)

L3 = [0, 1, 2, 'a', [1, 2]]
suma_maxima_subsecuencia(L3)