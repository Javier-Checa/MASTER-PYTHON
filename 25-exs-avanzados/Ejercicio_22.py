## Ejercicio 22 ##

def miFuncionEnumerate(sec, indice_inicio=0):
    # inicialización del contador
    contador = indice_inicio
    # recorrer cada elemento de la secuencia 
    # pasada como parámetro
    for elemento in sec:
        # yield devuelve un generador
        yield contador, elemento
        # incrementar el contador
        contador += 1

# Pruebas de verificación
lst = ['x', 'y', 'z']
for idx, valor in miFuncionEnumerate(lst):
    print(idx, valor)
# Output: 0 x
#         1 y
#         2 z
print("\n")
for idx, valor in miFuncionEnumerate(lst, indice_inicio=8):
    print(idx, valor)
# Output: 8 x
#         9 y
#         10 z









def miFuncionEnumerate(sec, indice_inicio=0):
    # inicialización del contador
    contador = indice_inicio
    # recorrer cada elemento de la secuencia 
    # pasada como parámetro
    for elemento in sec:
        # yield devuelve un generador
        yield contador, elemento
        # incrementar el contador
        contador += 1

# Pruebas de verificación
lst = ['x', 'y', 'z']
for idx, valor in miFuncionEnumerate(lst):
    print(idx, valor)
# Output: 0 x
#         1 y
#         2 z
print("\n")
for idx, valor in miFuncionEnumerate(lst, indice_inicio=8):
    print(idx, valor)
# Output: 8 x
#         9 y
#         10 z