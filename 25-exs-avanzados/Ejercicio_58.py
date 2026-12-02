## Ejercicio 58 ## 

def cifrado_cesar(texto, desplazamiento):
    texto_cifrado = ""
    # El desplazamiento se toma módulo 26 para manejar los casos en los que el desplazamiento es mayor que 26
    desplazamiento = desplazamiento % 26 
    # Para cada carácter del texto
    for caracter in texto:
        # Verificamos si el carácter es una letra
        if caracter.isalpha():
            # Si el carácter es una letra mayúscula
            if caracter.isupper():
                ## Cifrado del carácter
                texto_cifrado += chr((ord(caracter) - 65 + desplazamiento) % 26 + 65)
            # Si es una letra minúscula
            else:
                ## Cifrado del carácter
                texto_cifrado += chr((ord(caracter) - 97 + desplazamiento) % 26 + 97)
        else:
            # Los caracteres no alfabéticos permanecen sin cambios
            texto_cifrado += caracter 

    return texto_cifrado

# Pruebas de verificación
texto = "Hola a todos"
desplazamiento = 3
texto_cifrado = cifrado_cesar(texto, desplazamiento)
print(texto_cifrado)