## Ejercicio 42 ## 

def ordenarMultNivelLista(L):
    def contiene_cadena(elt):
        """
        Función que permite verificar si
        el elemento elt (tuplas y listas incluidas) es una cadena str
        o contiene una cadena str
        """
        # si el elemento es una cadena
        if isinstance(elt, str):
            # entonces devolvemos True
            return True
        # si el elemento es una lista o una tupla
        if isinstance(elt, (list, tuple)):
            # recorrer cada elemento de elt
            # basta con que un solo elemento sea una cadena
            ## y devolvemos True
            return any(contiene_cadena(e) for e in elt)
        # de lo contrario, devolvemos False
        return False

    # Verificamos si la lista L contiene una cadena de caracteres
    if any(contiene_cadena(elt) for elt in L):
        return "La lista ingresada no debe contener cadenas de caracteres."

    # Función para obtener la clave de ordenación
    def clave_de_orden(elt):
        # si el elemento es una lista o una tupla
        if isinstance(elt, (list, tuple)):
            # ordenaremos según el primer elemento
            return elt[0]
        return elt

    # Utilizamos la función sort() para ordenar en
    # orden descendente usando la clave de orden
    L.sort(key = clave_de_orden, reverse = True)

    return L

# Pruebas de verificación
L1 = [8, 1, -1, [3, 11], (0, -4)]
L2 = [0, [-2, [1, 3, 8]], (0, 1, 2), 5]
L3 = [-1, -5, ('a', 9), 8, 10]

print(ordenarMultNivelLista(L1))  # [8, [3, 11], 1, (0, -4), -1]
print(ordenarMultNivelLista(L2))  # [5, (0, 1, 2), 0, [-2, [1, 3, 8]]]
print(ordenarMultNivelLista(L3))  # La lista ingresada no debe contener cadenas de caracteres.








# Pruebas de verificación
L1 = [8, 1, -1, [3, 11], (0, -4)]
L2 = [0, [-2, [1, 3, 8]], (0, 1, 2), 5]
L3 = [-1, -5, ('a', 9), 8, 10]

print(ordenarMultNivelLista(L1))  # [8, [3, 11], 1, (0, -4), -1]
print(ordenarMultNivelLista(L2))  # [5, (0, 1, 2), 0, [-2, [1, 3, 8]]]
print(ordenarMultNivelLista(L3))  # La lista ingresada no debe contener cadenas de caracteres.