## Ejercicio 47 ## 

import networkx as nx
import matplotlib.pyplot as plt

def visualizarUnGrafo(lista_adyacencia):
    # Creación de un nuevo objeto grafo 
    # no dirigido vacío
    grafo = nx.Graph()
    
    # Añadimos aristas al grafo
    # este primer bucle permite iterar sobre cada nodo
    # en la lista de adyacencia para obtener tanto los nodos
    # como sus vecinos
    for nodo, vecinos in enumerate(lista_adyacencia):
        # para cada vecino
        for vecino in vecinos:
            # añadimos una arista entre el nodo 
            # y el vecino
            grafo.add_edge(nodo, vecino)

    disposicion_nodos = nx.spring_layout(grafo) 

    nx.draw(grafo, disposicion_nodos, with_labels=True, node_color='lightblue', node_size=500, font_size=15, font_color='black', edge_color='gray')

    plt.show()

# Pruebas de verificación 
lista_adyacencia_1 = [
    [1, 2],  
    [0, 2, 3], 
    [0, 1],    
    [1, 4],    
    [3]
]

visualizarUnGrafo(lista_adyacencia_1)

lista_adyacencia_2 = [
    [1, 2, 3, 4],  
    [0],          
    [0],           
    [0],           
    [0]    
]

visualizarUnGrafo(lista_adyacencia_2)