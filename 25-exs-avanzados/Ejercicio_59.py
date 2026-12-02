## Ejercicio 59 ## 

def descifrado_cesar(texto, desplazamiento):
    texto_descifrado = ""
    # El desplazamiento se toma módulo 26 para manejar los casos en los que el desplazamiento es mayor que 26
    desplazamiento = desplazamiento % 26  
    
    for caracter in texto:
        # Verificamos si el carácter es una letra
        if caracter.isalpha():  
            # Si el carácter es una letra mayúscula
            if caracter.isupper():
                # Descifrado del carácter
                texto_descifrado += chr((ord(caracter) - 65 - desplazamiento) % 26 + 65)
            # Si es una letra minúscula
            else:
                # Descifrado del carácter
                texto_descifrado += chr((ord(caracter) - 97 - desplazamiento) % 26 + 97)
        else:
            # Los caracteres no alfabéticos permanecen sin cambios
            texto_descifrado += caracter 
    
    return texto_descifrado

# Pruebas de verificación
texto = "Krod d wrgrv"
desplazamiento = 3
texto_descifrado = descifrado_cesar(texto, desplazamiento)
print(texto_descifrado)