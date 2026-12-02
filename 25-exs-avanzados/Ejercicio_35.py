## Ejercicio 35 ## 

import itertools

def combinacion_unicas_tuplas(listas):

    # Usa itertools.product para generar todas las combinaciones únicas
    resultado = set(itertools.product(*listas))
    return resultado

# Pruebas de verificación
L1 = [[1, 2], [3, 4], [5, 6]]
resultado = combinacion_unicas_tuplas(L1)
print(resultado)  