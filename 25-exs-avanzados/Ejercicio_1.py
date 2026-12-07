## Ejercicio 1 ##

## Importación del módulo regex para el uso 
## de expresiones regulares
import re

def verifCaracCadenas(cadena):
    # compila la expresión regular
    exp_reg_objeto = re.compile(r"[^a-z0-9.?!,' ]")
    # buscar en la cadena
    cadena = exp_reg_objeto.search(cadena)
    # devolver True si hay una coincidencia, 
    # False en caso contrario
    return not bool(cadena)

## Pruebas de verificación
print("Prueba 1:", verifCaracCadenas("hola, me llamo laurentine.")) 
print("Prueba 2:", verifCaracCadenas("tengo 45 años."))
print("Prueba 3:", verifCaracCadenas("mi contraseña es: #?**$ù"))