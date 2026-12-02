## Ejercicio 87

import sqlite3

def eliminar_tablas(nombre_bdd):
    # Nos conectamos a la base de datos
    conexion = sqlite3.connect(nombre_bdd)
    cursor = conexion.cursor()

    # Extraemos el nombre de todas las tablas existentes en esta BDD
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tablas = cursor.fetchall()

    # Eliminamos cada tabla de la BDD
    for nombre_tabla in tablas:
        cursor.execute(f"DROP TABLE IF EXISTS {nombre_tabla[0]};")
        print(f"La tabla {nombre_tabla[0]} ha sido eliminada con éxito.")

    # Confirmamos los cambios y cerramos la conexión
    conexion.commit()
    conexion.close()

# Pruebas de verificación
# eliminar_tablas('location.db')
eliminar_tablas('gestion_facturas.db')