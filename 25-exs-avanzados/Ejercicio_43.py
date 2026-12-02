## Ejercicio 43 ##  

def buscarCaminoBosque(cuadricula2D):
    # si la lista matriz2D no está vacía
    if cuadricula2D:
        # verificamos si alguna sublista en
        # matriz2D está vacía
        for i in range(len(cuadricula2D)):
            if not cuadricula2D[i]:
                # devolvemos False si alguna sublista
                # está vacía
                return False
    # Si la lista matriz2D está vacía
    else: 
        return False

    filas, columnas = len(cuadricula2D), len(cuadricula2D[0])
    # si hay un camino bloqueado en el punto de inicio 
    # o un camino bloqueado en el destino
    if cuadricula2D[0][0] == 1 or cuadricula2D[filas - 1][columnas - 1] == 1:
        # entonces no existe un camino libre en el bosque
        return False
    
    # Las diferentes posibilidades de movimiento: 
    # derecha, abajo, izquierda, arriba
    direcciones = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    # creamos una pila "stack" útil para el algoritmo DFS
    # que contendrá las posiciones a explorar 
    # en forma de coordenadas (x, y)
    stack = [(0, 0)]
    # creamos un conjunto que contendrá las
    # posiciones/caminos ya visitados
    visitado = set()
    visitado.add((0, 0))

    # mientras haya caminos a explorar
    while stack:
        # desempilar(eliminar) el último elemento de la pila
        coord_x, coord_y = stack.pop()

        # verificar si hemos llegado a la esquina inferior derecha
        if coord_x == filas - 1 and coord_y == columnas - 1:
            # si es así, entonces existe un camino
            # en el bosque
            return True

        for direccion_x, direccion_y in direcciones:
            # calculamos las coordenadas (x, y) de la nueva posición
            nueva_coord_x, nueva_coord_y = coord_x + direccion_x, coord_y + direccion_y

            # si la nueva posición no contiene un camino bloqueado y
            # no ha sido visitada
            if 0 <= nueva_coord_x < filas and 0 <= nueva_coord_y < columnas and \
               (nueva_coord_x, nueva_coord_y) not in visitado and cuadricula2D[nueva_coord_x][nueva_coord_y] == 0:
                # añadimos esta nueva posición a las posiciones ya exploradas
                stack.append((nueva_coord_x, nueva_coord_y))
                # añadimos esta nueva posición a las posiciones ya visitadas
                visitado.add((nueva_coord_x, nueva_coord_y))

    return False

# Pruebas de verificación
cuadricula2D = [
    [0, 1, 0, 0, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 1, 0, 0],
    [0, 1, 1, 0, 1],
    [0, 0, 1, 0, 0]
]

print(buscarCaminoBosque(cuadricula2D))