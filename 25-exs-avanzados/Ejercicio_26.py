## Ejercicio 26 ##

## Estas dos funciones recursivas se llaman una a la otra
## hasta alcanzar la condición de parada que es la cadena vacía
def cadena_par(cadena):
    # caso de parada: cadena vacía
    if cadena == "":
        # la cadena vacía es par
        return True  
    # llamada recursiva sobre el resto de la cadena
    return cadena_impar(cadena[1:])

def cadena_impar(cadena):
    if cadena == "":
        # la cadena vacía es par, por lo que retornamos
        # False en esta función
        return False 
    # llamada recursiva sobre el resto de la cadena
    return cadena_par(cadena[1:])

# Pruebas de verificación
print(cadena_par("abcd"))
print(cadena_impar("lkg"))
print(cadena_impar("abcd"))
print(cadena_par("lkg"))