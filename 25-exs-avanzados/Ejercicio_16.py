# Ejercicio 16 #

def SecLongitudMax(L):
    # Primero verificamos si la lista L proporcionada como entrada contiene al menos dos elementos
    if len(L) < 2:
        # si no es el caso, lanzar un error
        raise ValueError("la lista L no tiene una subsecuencia con números consecutivos")
    
    # Convertimos la lista L en un conjunto para eliminar duplicados
    # y para conocer los diferentes números que componen la lista L
    numeros_L = set(L)
    # Inicializar la lista que contendrá la secuencia más larga
    secuencia_mas_larga = []

    # Para cada número en la lista
    for numero in L:
        # Verificamos si este número es el comienzo de una secuencia
        # simplemente comprobando que numero-1 no existe en numeros_L
        if numero - 1 not in numeros_L:
            numero_actual = numero
            secuencia_actual = []

            # mientras que el numero_actual esté en numeros_L
            while numero_actual in numeros_L:
                # lo agregamos a la secuencia actual
                secuencia_actual.append(numero_actual)
                # incrementar numero_actual en 1
                numero_actual += 1
                # => después de incrementar en 1; si el numero_actual todavía
                # está en numeros_L, el programa no sale del bucle

            # Una vez que salimos del bucle, vemos si la secuencia actual encontrada
            # es más larga que la secuencia anterior (que está almacenada en secuencia_mas_larga)
            if len(secuencia_actual) > len(secuencia_mas_larga):
                secuencia_mas_larga = secuencia_actual

    # Finalmente, verificamos si la secuencia más larga tiene al menos dos elementos consecutivos
    if len(secuencia_mas_larga) < 2:
        # si no es el caso, lanzar un error.
        raise ValueError("la lista L no tiene una subsecuencia con números consecutivos")

    return secuencia_mas_larga

# Pruebas de verificación
print(SecLongitudMax([3,9,-1,2,0,1,6]))  
print(SecLongitudMax([2,1,0]))          
print(SecLongitudMax([1,3]))