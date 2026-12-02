## Ejercicio 83

import sqlite3

####### Pregunta 1 ###############################################

# Creamos y nos conectamos a la base de datos location.db
conn = sqlite3.connect('location.db')
# Mostramos un mensaje indicando el éxito de la conexión
print("La base de datos 'location.db' ha sido creada con éxito.")
print("Está conectado a la base de datos 'location.db'.")

####### Pregunta 2 ###############################################
# Creamos un cursor
cursor = conn.cursor()

# Definimos el esquema de la tabla que queremos crear en la base de datos "location.db"
cursor.execute('''CREATE TABLE IF NOT EXISTS alquiler_coche (
                alquiler_id INTEGER PRIMARY KEY,
                marca TEXT,
                modelo TEXT,
                año INTEGER,
                cliente_id INTEGER,
                fecha_inicio TEXT,
                fecha_fin TEXT,
                costo_total INTEGER)''')

# Almacenamos los datos que queremos agregar en una lista de tuplas
datos_tabla8 = [
    (1, 'Toyota', 'Corolla', 2020, 3, '2023-03-01', '2023-03-07', 290),
    (2, 'Renault', 'Clio', 2019, 9, '2023-06-03', '2023-06-10', 315),
    (3, 'Ford', 'Fiesta', 2018, 7, '2023-06-05', '2023-06-12', 740),
    (4, 'Peugeot', '208', 2021, 5, '2023-06-08', '2023-06-15', 900),
    (5, 'BMW', 'Serie 3', 2022, 1, '2023-08-10', '2023-08-17', 300),
    (6, 'Audi', 'A4', 2019, 9, '2023-06-12', '2023-06-19', 190),
    (7, 'Mercedes', 'Clase C', 2021, 2, '2023-05-14', '2023-05-21', 350),
    (8, 'Honda', 'Civic', 2020, 6, '2023-02-16', '2023-02-23', 180),
    (9, 'Nissan', 'Qashqai', 2020, 4, '2023-03-18', '2023-03-25', 470),
    (10, 'Peugeot', '308', 2018, 3, '2023-01-20', '2023-01-27', 350)
]
# Insertamos los datos en la tabla alquiler_coche
cursor.executemany('INSERT OR IGNORE INTO alquiler_coche VALUES (?, ?, ?, ?, ?, ?, ?, ?)', datos_tabla8)
conn.commit()
print("Los datos de la tabla 8 se han insertado con éxito en la tabla 'alquiler_coche'.")

####### Pregunta 3 ###############################################

# Agregar tres líneas adicionales a la tabla alquiler_coche
tres_lineas_extra = [
    (11, 'Peugeot', '207', 2018, 5, '2022-02-16', '2022-02-23', 200),
    (12, 'Nissan', 'Qashqai', 2020, 6, '2019-12-18', '2019-12-25', 320),
    (13, 'Peugeot', '307', 2019, 5, '2020-04-20', '2020-05-05', 600)
]
# Insertamos las tres líneas adicionales
cursor.executemany('INSERT OR IGNORE INTO alquiler_coche VALUES (?, ?, ?, ?, ?, ?, ?, ?)', tres_lineas_extra)
conn.commit()
print("Las tres líneas adicionales se han insertado con éxito en la tabla 'alquiler_coche'.")

####### Pregunta 4 ###############################################

# Seleccionamos y mostramos todos los datos almacenados en la tabla 'alquiler_coche'
cursor.execute('SELECT * FROM alquiler_coche')
# Almacenamos el resultado en la variable 'res'
res = cursor.fetchall()
# Mostramos el contenido de la variable 'res'
for r in res:
    print(r)

# Cerramos la conexión
conn.close()