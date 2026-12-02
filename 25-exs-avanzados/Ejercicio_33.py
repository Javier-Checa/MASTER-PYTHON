## Ejercicio 33 ## 

def transfo_tuplas_dicc_anidado(L_tuplas):
    dict_anidado = {}
    
    for clave1, clave2, valor in L_tuplas:
        if clave1 not in dict_anidado:
            dict_anidado[clave1] = {}
        dict_anidado[clave1][clave2] = valor
    
    return dict_anidado

# Pruebas de verificación
L_tuplas1 = [('b', 'x', 3), ('b', 'y', -1), ('d', 'x', 0)]
resultado1 = transfo_tuplas_dicc_anidado(L_tuplas1)
print(resultado1) 

L_tuplas2 = [(9, 'd', 1), (8, 'x', 3), ('c', 'y', -2)]
resultado2 = transfo_tuplas_dicc_anidado(L_tuplas2)
print(resultado2) 