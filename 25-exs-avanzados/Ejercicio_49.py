## Ejercicio 49 ## 

## el cambio principal está en la función de pivote que ahora es 
## if sub_lista[j] > pivote: en lugar de if sub_lista[j] <= pivote:

def kElementosMasGrandes(L, k):
    # Verificación de los parámetros de entrada
    if not isinstance(L, list) or not isinstance(k, int):
        raise TypeError("El tipo de los parámetros proporcionados es incorrecto." + \
                        "L ::: Lista & k ::: int")
                        
    if not all(isinstance(x, (int, float)) for x in L):
        raise TypeError("La lista proporcionada como parámetro debe contener solo números")
        
    if (k <= 0 or k > len(L)) or not isinstance(k, int):
        raise TypeError("El parámetro k debe ser un entero positivo y menor que la longitud de L")

    def algoritmo_seleccion_rapida(sub_lista, idx_inicio, idx_fin, idx_k):
        """
        Función que implementa el algoritmo de selección rápida
        idx_inicio ::: índice de inicio de la sublista
        idx_fin ::: índice de fin de la sublista
        idx_k ::: índice del k-ésimo elemento más pequeño
        """
        # si idx_inicio = idx_fin, esto significa que hay 
        # solo un elemento en la sublista 
        if idx_inicio == idx_fin:
            # en este caso, devolvemos ese elemento
            return sub_lista[idx_inicio]

        # llamamos a la función de partición para reorganizar
        # los elementos alrededor de un pivote
        indice_pivote = particion(sub_lista, idx_inicio, idx_fin)
        # si idx_k es igual al índice del pivote
        if idx_k == indice_pivote:
            return sub_lista[idx_k]
        # si idx_k es menor que el índice del pivote 
        elif idx_k < indice_pivote:
            # Llamada recursiva que busca en la sublista izquierda
            return algoritmo_seleccion_rapida(sub_lista, idx_inicio, indice_pivote - 1, idx_k)
        # si idx_k es mayor que el índice del pivote
        else:
            # Llamada recursiva que busca en la sublista derecha
            return algoritmo_seleccion_rapida(sub_lista, indice_pivote + 1, idx_fin, idx_k)

    def particion(sub_lista, idx_inicio, idx_fin):
        """
        Función que particiona la sublista
        alrededor de un pivote
        """
        # elegimos el pivote como el último elemento 
        # de la sublista
        pivote = sub_lista[idx_fin]
        i = idx_inicio
        for j in range(idx_inicio, idx_fin):
            # si un elemento es mayor o igual al pivote
            if sub_lista[j] > pivote:
                # intercambiamos este elemento con el elemento en el índice i
                sub_lista[i], sub_lista[j] = sub_lista[j], sub_lista[i]
                i += 1
        # intercambiamos el pivote con el elemento en el índice i
        sub_lista[i], sub_lista[idx_fin] = sub_lista[idx_fin], sub_lista[i]
        return i

    # llamamos al algoritmo de selección rápida
    k_elementos_mas_grandes = algoritmo_seleccion_rapida(L.copy(), 0, len(L) - 1, k - 1)

    # encontrar los k elementos más grandes
    resultado_final = set()
    for numero in L:
        if numero >= k_elementos_mas_grandes:
            resultado_final.add(numero)
            if len(resultado_final) == k:
                break

    return resultado_final

# Pruebas de verificación
L1, k1 = [9, 2, -6, -1, 1, -3, -1], 3
print(kElementosMasGrandes(L1, k1))  # {1, 2, 9}

L2, k2 = [0, 4, 1, -3, 2, 8, -1], 1
print(kElementosMasGrandes(L2, k2))  # {8}

L3, k3 = [0, 1, 2, 'a', [1, 2]], 2
print(kElementosMasGrandes(L3, k3)) 