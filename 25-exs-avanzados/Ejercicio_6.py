## Ejercicio 6 ##

import re

def extraccion_info_servidor(info_log):
    # Definir la expresión regular para extraer la información
    exp_reg_log = re.compile(
        r'(?P<ip>\d+\.\d+\.\d+\.\d+) - - \[(?P<date>[^\]]+)\] "(?:GET|POST) [^\s]+ HTTP/1\.1" (?P<code>\d+) \d+'
    )
    # Extraer todas las coincidencias usando findall
    coincidencias = exp_reg_log.findall(info_log)
    
    # Crear una lista de tuplas con la información extraída
    resultado = [(coincidencia[0], coincidencia[1], coincidencia[2]) for coincidencia in coincidencias]
    
    return resultado

# Pruebas de verificación
info_log1 = """
192.168.0.1 - - [08/Jul/2023:09:22:16 +0000] "POST /login HTTP/1.1" 200 1024
172.16.0.2 - - [08/Jul/2023:10:11:32 +0000] "GET /home HTTP/1.1" 304 512
10.0.0.3 - - [09/Jul/2023:14:35:50 +0000] "GET /about.html HTTP/1.1" 200 1640
192.168.1.4 - - [09/Jul/2023:16:42:45 +0000] "POST /contact HTTP/1.1" 404 728
203.0.113.5 - - [10/Jul/2023:12:55:36 +0000] "GET /services HTTP/1.1" 200 1824
"""
# Resultado de la extracción
res_extraccion = extraccion_info_servidor(info_log1)
print(res_extraccion)