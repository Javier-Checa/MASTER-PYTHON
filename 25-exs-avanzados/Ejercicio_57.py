## Ejercicio 57 ## 

def buscar_palabra(grilla, palabra):
    filas = len(grilla)  # Número de filas en la grilla
    columnas = len(grilla[0])  # Número de columnas en la grilla

    def explorar_grilla_recursivamente(x, y, indice):
        # Si el índice alcanza la longitud de la palabra, significa 
        # que la palabra ha sido encontrada
        if indice == len(palabra):
            return True
        # Verificar los límites de la grilla y si la letra coincide
        if x < 0 or x >= filas or y < 0 or y >= columnas or grilla[x][y] != palabra[indice]:
            return False
        
        # Guardar la letra actual y marcar la casilla como visitada
        temp = grilla[x][y]
        grilla[x][y] = '#'
        
        # Explorar las cuatro direcciones: abajo, arriba, derecha, izquierda
        encontrado = (explorar_grilla_recursivamente(x + 1, y, indice + 1) or
                      explorar_grilla_recursivamente(x - 1, y, indice + 1) or
                      explorar_grilla_recursivamente(x, y + 1, indice + 1) or
                      explorar_grilla_recursivamente(x, y - 1, indice + 1))
        
        # Restaurar la letra actual
        grilla[x][y] = temp
        
        return encontrado
    
    # Verificar cada posición en la grilla como punto de partida
    for i in range(filas):
        for j in range(columnas):
            # Comenzar la búsqueda si la letra coincide con la primera letra de la palabra
            if grilla[i][j] == palabra[0]:
                if explorar_grilla_recursivamente(i, j, 0):
                    return True
    
    return False

# Pruebas de verificación
grilla1 = [
    ['A', 'B', 'C', 'E'],
    ['S', 'F', 'C', 'S'],
    ['A', 'D', 'E', 'E']
]
palabra1 = "ABCCED"
print(buscar_palabra(grilla1, palabra1))


grilla2 = [
    ['A', 'B', 'C', 'E'],
    ['S', 'F', 'C', 'S'],
    ['A', 'D', 'E', 'E']
]
palabra2 = "ABCB"
print(buscar_palabra(grilla2, palabra2))

grilla3 = [
    ['A', 'B', 'C', 'E'],
    ['S', 'F', 'C', 'S'],
    ['A', 'D', 'E', 'E']
]
palabra3 = "SFCS"
print(buscar_palabra(grilla3, palabra3))