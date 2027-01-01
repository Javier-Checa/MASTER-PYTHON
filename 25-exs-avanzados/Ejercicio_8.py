## Ejercicio 8 ##

def comprimirNumRLE(numero):
    numero_str = str(numero)
    n = len(numero_str)
    # Lista para almacenar el resultado
    resultado  = []
    i = 0

    while i < n:
        # inicialización de una variable para almacenar el número
        # de ocurrencias de un dígito
        num_occ = 1
        while i + 1 < n and numero_str[i] == numero_str[i + 1]:
            i += 1
            num_occ += 1
        resultado.append((int(numero_str[i]), num_occ))
        i += 1

    return resultado

def descomprimirNumRLE(lista_tuplas):
    resultado = ""
    # reconstrucción del número original
    for digito, num_occ in lista_tuplas:
        resultado  += str(digito) * num_occ
    
    return int(resultado)

# Pruebas de verificación
numero = 10103667711667
compresion_rle = comprimirNumRLE(numero)
print(f"La compresión del número '{numero}' es: {compresion_rle}") 

numero_descomprimido_rle = descomprimirNumRLE(compresion_rle)
print(f"La descompresión da: {numero_descomprimido_rle}") 