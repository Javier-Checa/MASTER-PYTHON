## Ejercicio 46 ## 

def esUnGrafoConectado(num_vertices, lista_aristas):
    """
    Esta función permite saber si un grafo es conectado 
    a partir del número de nodos y la lista de aristas
    """
    # Creamos la lista de adyacencia
    # La lista de adyacencia corresponde a la lista de vecinos
    # de cada nodo
    lista_adyacente = [[] for _ in range(num_vertices)]
    for i, j in lista_aristas:
        lista_adyacente[i].append(j)
        lista_adyacente[j].append(i)

    # Inicializamos una lista en False con un tamaño
    # que corresponde al número de nodos.
    # Esta lista nos permitirá conocer los nodos
    # que ya han sido visitados (False = no visitado)
    visitado = [False] * num_vertices

    # Función recursiva para DFS
    def busqueda_en_profundidad(vertice_actual):
        """Función que realiza el recorrido en profundidad"""
        # si un nodo es visitado, modificamos la lista "visitado"
        # poniendo un True en lugar de False
        visitado[vertice_actual] = True
        # para cada vecino del nodo actual
        for vecino in lista_adyacente[vertice_actual]:
            # si el vecino no ha sido visitado
            if not visitado[vecino]:
                # la función busqueda_en_profundidad se llama
                # recursivamente sobre este vecino
                busqueda_en_profundidad(vecino)

    # Comenzamos la búsqueda en profundidad
    # a partir del nodo 0
    busqueda_en_profundidad(0)

    # Verificación de la conectividad
    # verificando que todos los nodos han sido visitados
    return all(visitado)

num_vertices1 , lista_aristas1 = 5 , [(0, 1), (0, 2), (1, 2), (1, 3), (3, 4)]
print("Grafo 1 :", esUnGrafoConectado(num_vertices1, lista_aristas1)) 

num_vertices2 , lista_aristas2 = 6 , [(0, 1), (0, 2), (3, 4), (3, 5)]
print("Grafo 2 :", esUnGrafoConectado(num_vertices2 , lista_aristas2))