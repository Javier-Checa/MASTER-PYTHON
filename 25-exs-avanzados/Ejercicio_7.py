## Ejercicio 7 ##

import re

def extraer_y_reemplazar(texto, patron, reemplazo, contexto):
    # Definir el patrón combinado para asegurar que el contexto y el patrón coincidan correctamente
    patron_combinado = re.compile(f'({contexto})', flags=re.DOTALL)
    
    # Función para realizar el reemplazo en el contexto coincidente
    def reemplazar_en_contexto(match):
        contenido_contexto = match.group(1)
        contenido_reemplazado = re.sub(patron, reemplazo, contenido_contexto)
        return contenido_reemplazado

    # Aplicar el patrón combinado y reemplazar en el contexto
    texto_resultante = re.sub(patron_combinado, reemplazar_en_contexto, texto)
    
    return texto_resultante

# Pruebas de verificación
texto1 = "Este es un texto de ejemplo (con algunos patrones) y más texto. Otro patrón aquí."
patron1 = r'patrones?' 
reemplazo1 = 'REEMPLAZADOS' 
contexto1 = r'\(.*?\)'  # Solo reemplazar 'patrones' dentro de los paréntesis.

texto_reemplazado1 = extraer_y_reemplazar(texto1, patron1, reemplazo1, contexto1) 
print(texto_reemplazado1)

texto2 = "Aquí hay una lista [gato, perro, gatos, pájaros] y otro gato aquí."
patron2 = r'gatos?'
reemplazo2 = 'FELINO'
contexto2 = r'\[.*?\]'  # Solo reemplazar 'gatos' dentro de los corchetes [ ]

texto_reemplazado2 = extraer_y_reemplazar(texto2, patron2, reemplazo2, contexto2)
print(texto_reemplazado2)