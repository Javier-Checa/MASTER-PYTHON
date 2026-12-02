## Ejercicio 54 ## 

import random
import math

def distancia_euclidiana(punto1, punto2):
    """ Función para calcular la distancia euclidiana entre dos puntos """
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(punto1, punto2)))

def asignar_puntos_a_clusters(datos, centros):
    """ Función para asignar los puntos a los clusters más cercanos """
    # Creamos una lista vacía para cada centro
    clusters = [[] for _ in centros]
    # Recorremos todos los puntos de nuestros datos
    for punto in datos:
        # Calculamos la distancia de cada punto a cada centro
        distancias = [distancia_euclidiana(punto, centro) for centro in centros]
        # Encontramos el índice del centro más cercano
        indice_cluster = distancias.index(min(distancias))
        # Agregamos el punto al cluster correspondiente
        clusters[indice_cluster].append(punto)
    return clusters

def calcular_nuevos_centros(clusters):
    """ Función para calcular los nuevos centros de los clusters """
    nuevos_centros = []
    for cluster in clusters:
        # Ignorar los clusters vacíos
        if len(cluster) == 0:
            continue
        # Calculamos el nuevo centro como el promedio de los puntos en el cluster
        nuevo_centro = tuple(sum(dim) / len(cluster) for dim in zip(*cluster))
        nuevos_centros.append(nuevo_centro)
    return nuevos_centros

def k_means(k, datos, max_iteraciones=100):
    """Función principal del algoritmo k-means"""
    # Paso 1: Inicializamos los centros aleatoriamente entre los puntos de datos
    centros = random.sample(datos, k)
    
    for _ in range(max_iteraciones):
        # Paso 2: Asignamos cada punto al centro más cercano
        clusters = asignar_puntos_a_clusters(datos, centros)
        
        # Paso 3: Calculamos los nuevos centros a partir de los clusters
        nuevos_centros = calcular_nuevos_centros(clusters)
        
        # Paso 4: Verificamos la convergencia (si los centros no cambian)
        if nuevos_centros == centros:
            # Salimos del bucle si los centros no cambian
            break
        # Actualizamos los centros
        centros = nuevos_centros
    
    # Devolvemos los centros y los clusters
    return centros, clusters

# Pruebas de verificación
datos = [(1, 2), (2, 3), (3, 4), (8, 8), (9, 9), (10, 10)]
k = 2
centros, clusters = k_means(k, datos)

print("Centros de los clusters:", centros)
print("Asignación de puntos:")
for i, cluster in enumerate(clusters):
    print(f"Cluster {i}: {cluster}")