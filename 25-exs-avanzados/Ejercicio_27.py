## Ejercicio 27 ##

def anidacion_impar(L):
    return profundidad_impar(L, 1)

def anidacion_par(L):
    return profundidad_par(L, 1)

def profundidad_impar(L, profundidad):
    # verificamos si hay más sublistas en L
    if not any(isinstance(j, list) for j in L):
        # retorna True si la profundidad actual es impar
        # y False en caso contrario
        return profundidad % 2 != 0
    # si existe una sublista en L
    else:
        # recorrer todos los elementos de L
        for j in L:
            # si el elemento es una lista
            if isinstance(j, list):
                # hacer una llamada recursiva con una
                # profundidad incrementada en 1
                return profundidad_par(j, profundidad + 1)

def profundidad_par(L, profundidad):
    # verificamos si hay más sublistas en L
    if not any(isinstance(j, list) for j in L):
        # retorna True si la profundidad actual es par 
        # y False en caso contrario
        return profundidad % 2 == 0
    # si existe una sublista en L
    else:
        # recorrer cada elemento de L
        for j in L:
            # si este elemento es una lista
            if isinstance(j, list):
                # hacer una llamada recursiva con una
                # profundidad incrementada en 1
                return profundidad_impar(j, profundidad + 1)

# Pruebas de verificación
print(anidacion_par([0, 0, 1, [1, [2, 3]]]))
print(anidacion_impar([0, 0, 1, [1, [2, 3]]]))
print(anidacion_par([1, 2, [-3, 'a']]))
print(anidacion_impar([1, 2, [-3, 'a']]))