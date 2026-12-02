## Ejercicio 28 ##

def operacionLista(L):
    # eliminamos los elementos que no son enteros, y los enteros
    # que no son pares de la lista L.
    enteros_pares = list(filter(lambda x: isinstance(x, int) and x % 2 == 0, L))
    
    # calculamos el cuadrado de todos los números enteros que quedan
    # en la lista L después de aplicar el filtro anterior
    cuadrados_numeros = list(map(lambda x: x ** 2, enteros_pares))
    
    # eliminamos todos los números (después de calcular el cuadrado) que son
    # estrictamente inferiores a 20
    cuadrados_numeros_filtrados = list(filter(lambda x: x >= 20, cuadrados_numeros))
    
    # ordenamos la lista en orden descendente
    cuadrados_numeros_filtrados_desc = sorted(cuadrados_numeros_filtrados, reverse=True)
    
    return cuadrados_numeros_filtrados_desc

# Pruebas de verificación
L1 = ["9", 1, 4, "abc", True, 10, 20]
L2 = ["a", 16, 9, "abc", False, [30, 40], {1: "abc"}]
L3 = []

print(operacionLista(L1))
print(operacionLista(L2))
print(operacionLista(L3))