## Ejercicio 51 ## 

def subsecuencia_mas_larga_creciente(L):
    # si la lista L está vacía
    if len(L) == 0:
        # entonces la sublista es una lista vacía
        # de longitud 0
        return [], 0

    # inicialización de una lista para almacenar la longitud de la sub-
    # secuencia más larga que termina en el índice i
    pls = [1] * len(L)  
    # inicialización de una lista para almacenar el índice anterior de
    # cada elemento en la subsecuencia más larga que termina en el índice i
    anterior = [-1] * len(L)

    # llenado de las listas pls y anterior.
    # recorremos cada elemento de la lista L
    for i in range(1, len(L)):
        # recorremos cada elemento que precede al elemento
        # actual en el índice i
        for j in range(i):
            # verificamos si el elemento actual en el índice i
            # es mayor que el elemento en el índice j
            # (para que la sublista sea creciente)
            # y verificamos si podemos aumentar pls[i] incluyendo pls[j]
            if L[i] > L[j] and pls[i] < pls[j] + 1:
                # actualizamos pls para obtener la nueva longitud actual
                # de la subsecuencia
                pls[i] = pls[j] + 1
                # y actualizamos "anterior" para tener
                # el índice del elemento anterior en pls
                anterior[i] = j

    # Buscar el índice del valor máximo de la 
    # subsecuencia encontrada
    indice_max = pls.index(max(pls))

    # Ahora reconstruimos la subsecuencia más larga
    subsecuencia_mas_larga = []
    while indice_max != -1:
        subsecuencia_mas_larga.append(L[indice_max])
        indice_max = anterior[indice_max]

    # la secuencia se construyó al revés
    # por lo que es necesario invertirla en orden creciente
    subsecuencia_mas_larga.reverse()

    return subsecuencia_mas_larga, max(pls)

# Ejemplo de uso
L1 = [10, 22, 9, 33, 21, 50, 41, 60, 80]
sublista1 , longitud1 = subsecuencia_mas_larga_creciente(L1)
print("Sublista más larga creciente de L1:", sublista1)
print("Longitud correspondiente:", longitud1)

print("\n")

L2 = [1, 3, -1 , 0 , 9, -3 , 4]
sublista2 , longitud2 = subsecuencia_mas_larga_creciente(L2)
print("Sublista más larga creciente de L2:", sublista2)
print("Longitud correspondiente:", longitud2)