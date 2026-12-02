## Ejercicio 53 ## 

from collections import deque, defaultdict

def planificar_tareas(L_tareas, L_dependencias):
    # Diccionario que representará
    # las relaciones entre las tareas
    grafo = defaultdict(list)
    # Diccionario que llevará un seguimiento del número de dependencias de 
    # cada tarea (es decir, el número de tareas que deben ejecutarse antes de esta tarea)
    grado_entrada = {tarea: 0 for tarea in L_tareas}

    # Construcción del grafo y actualización de los grados de entrada
    # Para cada dependencia (tarea1, tarea2)
    for dep in L_dependencias:
        tarea1, tarea2 = dep
        # Agregar tarea2 a la lista de dependientes de tarea1
        grafo[tarea1].append(tarea2)
        # Incrementar el grado de entrada de tarea2 en 1, indicando que otra
        # tarea debe ejecutarse antes de tarea2
        grado_entrada[tarea2] += 1
    
    # Inicialización de la cola
    # Agregar a la cola todas las tareas con grado de entrada cero, es decir, que no tienen
    # dependencias y pueden ejecutarse de inmediato
    cola = deque([tarea for tarea in L_tareas if grado_entrada[tarea] == 0])
    
    # Lista para almacenar el orden del ordenamiento topológico
    # el orden de llenado de esta lista debe respetar las dependencias
    orden_topologico = []
    
    # Proceso de ordenamiento topológico
    while cola:
        # quitar una tarea de la cola
        tarea_actual = cola.popleft()
        # agregar la tarea actual al orden topológico
        orden_topologico.append(tarea_actual)
        
        # Reducir el grado de entrada de los nodos dependientes
        # para cada tarea dependiente de la tarea actual
        for vecino in grafo[tarea_actual]:
            # Reducir el grado de entrada de la tarea dependiente
            grado_entrada[vecino] -= 1
            # Si la tarea dependiente ya no tiene dependencias
            if grado_entrada[vecino] == 0:
                # agregar la tarea dependiente a la cola
                cola.append(vecino)
    
    # Si el orden topológico no contiene todas las tareas, hay un ciclo
    if len(orden_topologico) != len(L_tareas):
        raise Exception("Imposible respetar las dependencias.")

    # devolver el orden del ordenamiento topológico
    return orden_topologico

# Pruebas de verificación
L1_tareas = ['a', 'b', 'c', 'd']
L1_dependencias = [('a' , 'd') , ('b' , 'd'), ('c' , 'a')]
print("Primera planificación de tareas:", planificar_tareas(L1_tareas, L1_dependencias))


L2_tareas = ['a', 'b', 'c', 'd', 'e'] 
L2_dependencias = [('a', 'c'), ('b', 'c'), ('c', 'd'), ('d', 'e')]
print("Segunda planificación de tareas:", planificar_tareas(L2_tareas, L2_dependencias))

L3_tareas = ['m', 'n', 'o', 'p'] 
L3_dependencias = [('m', 'n'), ('m', 'o'), ('n', 'p'), ('o', 'p')]
print("Tercera planificación de tareas:", planificar_tareas(L3_tareas, L3_dependencias)) 

L4_tareas = ['a', 'b', 'c'] 
L4_dependencias = [('a', 'b'), ('b', 'c'), ('c', 'a')]
print("Cuarta planificación de tareas:", planificar_tareas(L4_tareas, L4_dependencias))