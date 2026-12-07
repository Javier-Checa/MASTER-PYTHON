## Ejercicio 9 ##

while True:
    cifras_ingresadas = input("Por favor, ingrese una secuencia de cifras separadas por comas, puntos, puntos y comas o espacios: ")
    # Si la cadena ingresada por el usuario contiene solo cifras
    if any(cifra.isalpha() for cifra in cifras_ingresadas):
        print("Solo se aceptan dígitos. Por favor, ingrese la información nuevamente.")
        continue
    # Si la cadena ingresada por el usuario contiene otros separadores entre las cifras
    if not all(cifra.isdigit() or cifra in ",;. " for cifra in cifras_ingresadas):
        print("Solo se permiten los separadores (, ; . o espacio). Por favor, ingrese la información nuevamente.")
        continue

    # Eliminación de los separadores u otros, manteniendo solo las cifras en forma de lista
    lista_de_cifras_str = ''.join(cifra if cifra.isdigit() else ' ' for cifra in cifras_ingresadas).split()
    # Cambio de tipo de los elementos de la lista a enteros
    lista_de_cifras_int = [int(cifra) for cifra in lista_de_cifras_str]

    # Verificar si a partir de la cadena ingresada podemos crear una lista anidada
    # con sublistas que contengan 3 elementos
    if len(lista_de_cifras_int) % 3 != 0:
        print("No es posible crear una lista anidada donde cada sublista contenga 3 cifras.")
        continue

    # Creación de sublistas donde cada sublista contiene tres cifras
    resultado_final = [lista_de_cifras_int[i:i+3] for i in range(0, len(lista_de_cifras_int), 3)]
    break

# Ejecución del programa
print(resultado_final)