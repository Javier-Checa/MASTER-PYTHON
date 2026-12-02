## Ejercicio 89

import threading

# El nombre de los archivos descargados en el ejercicio 71
nombre_archivo_csv = "file_example_CSV_5000.csv"
nombre_archivo_json = "file_example_JSON_1kb.json"

# Inicializamos un candado
candado = threading.Lock()

# Inicializamos una variable global que contendrá el número total
# de caracteres de todos los archivos
num_total_caracteres = 0

def contar_caracteres(nombre_archivo):
    """
    Función que permite calcular el número de caracteres de un archivo 'nombre_archivo',
    actualizando la variable global 'num_total_caracteres'
    """
    # Indicamos que num_total_caracteres es una variable global
    global num_total_caracteres
    # Bloque de manejo de errores
    try:
        # Abrimos el archivo 'nombre_archivo' en modo lectura
        with open(nombre_archivo, 'r', encoding='utf-8') as f:
            # Almacenamos el contenido del archivo en una variable
            contenido = f.read()
            # Calculamos el número de caracteres
            num_caracteres = len(contenido)
            print(f"Número de caracteres en el archivo '{nombre_archivo}': {num_caracteres}")
            # Usamos un candado para actualizar el número total de caracteres
            with candado:
                num_total_caracteres += num_caracteres
    # En caso de error en el bloque try
    except Exception as e:
        # Capturamos la excepción y mostramos un mensaje
        print(f"Error al contar los caracteres del archivo '{nombre_archivo}'. Error: {e}")

# Creamos threads para calcular el número de caracteres en cada archivo
thread_csv = threading.Thread(target = contar_caracteres, args=(nombre_archivo_csv,))
thread_json = threading.Thread(target = contar_caracteres, args=(nombre_archivo_json,))

# Iniciamos los threads
thread_csv.start()
thread_json.start()

# Esperamos que los threads finalicen
thread_csv.join()
thread_json.join()

# Mostramos el número total de caracteres
print(f"El número total de caracteres en los archivos '{nombre_archivo_csv}' y '{nombre_archivo_json}' es {num_total_caracteres}.")