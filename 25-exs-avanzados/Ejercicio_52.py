## Ejercicio 52 ## 

def PermutacionLista(L):
    
    def permutar(lista):
        # Caso base: Si la lista está vacía, devolvemos una lista vacía
        if len(lista) == 0:
            return []
        
        # Caso base: Si la lista tiene un elemento, devolvemos una lista
        # con un solo elemento
        if len(lista) == 1:
            return [lista]

        # Caso recursivo
        permutaciones = []
        for i in range(len(lista)):
            # Extraer el elemento actual
            elt_actual = lista[i]
            # Los elementos restantes:
            elts_restantes = lista[:i] + lista[i+1:]
            # Generamos las permutaciones para los elementos restantes
            for p in permutar(elts_restantes):
                permutaciones.append([elt_actual] + p)
        
        return permutaciones
    
    return permutar(L)

# Pruebas de verificación
L1 = [1, 2, 3]
PermutacionLista(L1)