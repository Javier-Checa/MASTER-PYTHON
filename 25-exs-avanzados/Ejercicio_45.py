## Ejercicio 45 ## 

from collections import deque

class Nodo:
    """
    Esta clase nos servirá para construir nuestro árbol
    """
    def __init__(self, valor, izquierda = None, derecha = None):
        self.valor = valor
        self.izquierda = None
        self.derecha = None

def contarNodosArbol(raiz, nivel):
    # el caso en que el árbol esté vacío
    if not raiz:
        # devolver 0
        return 0
    # inicialización de la cola "queue" con la raíz
    # del árbol
    queue = deque([(raiz, 0)])
    numero_nodos = 0
    # implementación del algoritmo de búsqueda en anchura (BFS)
    while queue:
        nodo, nivel_actual = queue.popleft()

        if nivel_actual == nivel:
            numero_nodos += 1
        elif nivel_actual < nivel:
            if nodo.izquierda:
                queue.append((nodo.izquierda, nivel_actual + 1))
            if nodo.derecha:
                queue.append((nodo.derecha, nivel_actual + 1))

    return numero_nodos

# Ejemplo de prueba
if __name__ == "__main__":
    # Construcción del árbol binario
    raiz = Nodo(1)
    raiz.izquierda = Nodo(2)
    raiz.derecha = Nodo(3)
    raiz.izquierda.izquierda = Nodo(4)
    raiz.izquierda.derecha = Nodo(5)
    raiz.derecha.izquierda = Nodo(6)
    raiz.derecha.derecha = Nodo(7)
    raiz.izquierda.izquierda.izquierda = Nodo(8)
    raiz.izquierda.izquierda.derecha = Nodo(9)
    
    nivel = 2
    print(contarNodosArbol(raiz, nivel))