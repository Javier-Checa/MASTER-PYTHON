## Ejercicio 24 ## 
 
def verifCorchetes(texto, tipo_corchete):
    # definición de los diferentes pares de paréntesis
    pares_paren = {'{': '}', '(': ')', '[': ']'}
    
    # verificar si el tipo de paréntesis especificado es válido
    if tipo_corchete not in pares_paren:
        raise ValueError("El tipo de paréntesis especificado es inválido. Use '{', '(', o '['.")
    
    # definir los paréntesis de apertura y cierre
    apertura_paren, cierre_paren = tipo_corchete, pares_paren[tipo_corchete]

    # verificar si el tipo de paréntesis especificado existe en el texto
    if texto.find(apertura_paren) == -1 and texto.find(cierre_paren) == -1:
        raise ValueError("El paréntesis especificado no existe en el texto")
    
    def verificacion(texto, ind, contador):
        """ Función recursiva para verificar los paréntesis """
        if ind == len(texto):
            return contador == 0
        if texto[ind] == apertura_paren:
            return verificacion(texto, ind + 1, contador + 1)
        elif texto[ind] == cierre_paren:
            if contador == 0:
                return False
            return verificacion(texto, ind + 1, contador - 1)
        return verificacion(texto, ind + 1, contador)
    
    # Llamada recursiva
    res_bool = verificacion(texto, 0, 0)    
    return res_bool

# Pruebas de verificación
texto1 = "{Hola, me llamo{Laurentine K.Masson}}"
tipo_corchete_1 = '{'
print(verifCorchetes(texto1, tipo_corchete_1))  # True

texto2 = "[100 ejercicios avanzados en python"
tipo_corchete_2 = '['
print(verifCorchetes(texto2, tipo_corchete_2))  # False

texto3 = "[100 ejercicios avanzados en python"
tipo_corchete_1 = '{'
print(verifCorchetes(texto3, tipo_corchete_1))