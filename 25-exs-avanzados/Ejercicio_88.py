## Ejercicio 88

import threading
import requests

# Las URLs de los archivos a descargar
url_archivo_csv = "https://file-examples.com/wp-content/storage/2017/02/file_example_CSV_5000.csv"
url_archivo_json = "https://file-examples.com/wp-content/storage/2017/02/file_example_JSON_1kb.json"

# Implementamos una función de descarga para estructurar mejor nuestro programa
def descargar_archivo(url):
    """Función que permite descargar un archivo desde una URL"""
    
    ## Extraemos el nombre del archivo
    nombre_archivo = url.split("/")[-1]
    # Bloque de manejo de errores
    try:
        # Obtenemos el recurso que se encuentra en la URL indicada
        respuesta = requests.get(url)
        # Lanzamos una excepción si la respuesta de la solicitud HTTP indica un error
        respuesta.raise_for_status()
        with open(nombre_archivo, 'wb') as archivo:
            archivo.write(respuesta.content)
        print(f"El archivo '{nombre_archivo}' ha sido descargado con éxito.")
    # Si la solicitud HTTP retorna un error, capturamos la excepción lanzada por 
    # "respuesta.raise_for_status()"
    except requests.exceptions.RequestException as e:
        # Entonces mostramos un mensaje
        print(f"Problema al descargar el archivo '{nombre_archivo}'.")

# Creamos threads para descargar los dos archivos simultáneamente
thread_csv = threading.Thread(target = descargar_archivo, args = (url_archivo_csv,))
thread_json = threading.Thread(target = descargar_archivo, args = (url_archivo_json,))

# Iniciamos los threads
thread_csv.start()
thread_json.start()

# Esperamos que los threads finalicen
thread_csv.join()
thread_json.join()

print("La descarga de los archivos ha finalizado.")