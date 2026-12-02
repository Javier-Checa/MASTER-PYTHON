## Ejercicio 48 ## 

def kElementosPequenos(L, k):
    
    # Verificamos si los parámetros proporcionados son del
    # tipo correcto: L => Lista & k => un entero
    if not isinstance(L, list) or not isinstance(k, int):
        return "El tipo de los parámetros proporcionados es incorrecto." + \
                "L ::: Lista & k ::: int"
    
    # Verificamos que todos los elementos en L
    # son números
    if not all(isinstance(x, (int, float)) for x in L):
        return "La lista proporcionada como parámetro debe contener solo números"

    # Verificamos si el entero k es válido
    if (k <= 0 or k > len(L)) or not isinstance(k, int):
        return "El parámetro k debe ser un entero positivo y menor que la longitud de L"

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
            # devolvemos los k elementos más pequeños
            # de la lista
            return sub_lista[:idx_k]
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
            # si un elemento es menor o igual al pivote
            if sub_lista[j] <= pivote:
                # intercambiamos este elemento con el elemento en el índice i
                sub_lista[i], sub_lista[j] = sub_lista[j], sub_lista[i]
                i += 1
        # intercambiamos el pivote con el elemento en el índice i
        sub_lista[i], sub_lista[idx_fin] = sub_lista[idx_fin], sub_lista[i]
        return i

    # Usamos la selección rápida para encontrar los k elementos más pequeños
    k_elementos_mas_pequenos = algoritmo_seleccion_rapida(L.copy(), 0, len(L) - 1, k)
    
    return set(k_elementos_mas_pequenos)

# Pruebas de verificación
L1, k1 = [9, 2, -6, -1, 1, -3, -1], 3
print(kElementosPequenos(L1, k1))  

L2, k2 = [0, 4, 1, -3, 2, 8, -1], 1
print(kElementosPequenos(L2, k2)) 

L3, k3 = [0, 1, 2, 'a', [1, 2]], 2
print(kElementosPequenos(L3, k3))

L4 , k4 = [0 , 4 , 1 , -3 , 2 , 8 , -1] , -1
print(kElementosPequenos(L4, k4))