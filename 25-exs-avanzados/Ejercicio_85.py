## Ejercicio 85

####### Pregunta 1 ###############################################
import sqlite3

# Nos conectamos a la base de datos location.db
conexion = sqlite3.connect('location.db')
cursor = conexion.cursor()

# Creamos el esquema de la nueva tabla 'clientes' que se almacenará en la base de datos "location.db"
cursor.execute('''
CREATE TABLE IF NOT EXISTS clientes (
    cliente_id INTEGER PRIMARY KEY,
    nombre TEXT,
    direccion TEXT,
    email TEXT,
    fecha_nacimiento DATE,
    fecha_obtencion_licencia DATE,
    puntos_fidelidad INTEGER,
    sexo TEXT,
    profesion TEXT,
    pais_origen TEXT
)
''')

# Almacenamos los datos de los clientes en una lista de tuplas
datos_clientes = [
    (1, 'Julien Dupont', '12 Rue de Paris, Paris', 'julien.dupont@ejemplo.com', '1981-01-25', '2000-03-22', 130, 'M', 'Ingeniero', 'Francia'),
    (2, 'Marie Leclerc', '34 Avenue de Lyon, Lyon', 'marie.leclerc@ejemplo.com', '1992-05-22', '2015-02-21', 75, 'F', 'Médico', 'Francia'),
    (3, 'Paul Lebas', '56 Boulevard de Nice, Nice', 'paul.lebas@ejemplo.com', '1981-03-29', '2001-01-15', 105, 'M', 'Abogado', 'Francia'),
    (4, 'Sophie Martin', '78 Rue de Marseille, Marseille', 'sophie.martin@ejemplo.com', '1991-05-03', '2010-08-30', 90, 'F', 'Arquitecta', 'Francia'),
    (5, 'Jack Steven', '90 Avenue de California, California', 'jack.steven@ejemplo.com', '1978-12-07', '2000-02-21', 210, 'M', 'Docente', 'Estados Unidos'),
    (6, 'Julietta Lefevre', '23 Rue de Lille, Lille', 'julie.lefevre@ejemplo.com', '1975-11-11', '1998-01-30', 180, 'F', 'Periodista', 'Italia'),
    (7, 'Michael Piette', '67 Boulevard de Londres, Londres', 'michael.piette@ejemplo.com', '1979-03-18', '1999-09-30', 240, 'M', 'Jefe de Proyecto', 'Inglaterra'),
    (8, 'Chloé Martinez', '89 Rue de Madrid, Madrid', 'chloe.martinez@ejemplo.com', '1995-06-10', '2014-04-25', 30, 'F', 'Estudiante', 'España'),
    (9, 'Laurent Corentin', '45 Avenue de Ginebra, Ginebra', 'laurent.corentin@ejemplo.com', '1969-08-14', '1989-02-01', 150, 'M', 'Consultor', 'Suiza'),
    (10, 'Emma Richard', '56 Rue de Bruselas, Bruselas', 'emma.richard@ejemplo.com', '1982-10-02', '2005-08-03', None, 'F', 'Farmacéutica', 'Bélgica'),
    (11, 'Corentin Dunord', '96 Rue de Lille, Lille', 'corentin.dunord@ejemplo.com', '1982-10-02', '2014-07-25', None, 'F', 'Farmacéutica', 'Francia')
]

cursor.execute('DELETE FROM clientes')
conexion.commit()
# Insertamos los datos de los clientes en la tabla correspondiente
cursor.executemany('''
INSERT OR IGNORE INTO clientes (cliente_id, nombre, direccion, email, fecha_nacimiento, fecha_obtencion_licencia, puntos_fidelidad, sexo, profesion, pais_origen)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
''', datos_clientes)

# Para guardar los datos de forma permanente en la base de datos
conexion.commit()

####### Pregunta 2 ###############################################
print("-" * 20)
print("Pregunta 1 :\n")
cursor.execute('''
SELECT DISTINCT c.nombre, c.direccion, c.email, c.profesion
FROM clientes c
INNER JOIN alquiler_coche l ON c.cliente_id = l.cliente_id
''')
resultados_q1 = cursor.fetchall()
for res in resultados_q1: 
    print(res)

####### Pregunta 3 ###############################################
print("-" * 20)
print("Pregunta 2 :\n")
cursor.execute('''
SELECT c.nombre
FROM clientes c
LEFT JOIN alquiler_coche l ON c.cliente_id = l.cliente_id
WHERE l.cliente_id IS NULL
''')
resultados_q2 = cursor.fetchall()
for res in resultados_q2: 
    print(res[0])

####### Pregunta 4 ###############################################
print("-" * 20)
print("Pregunta 3 :\n")
cursor.execute('''
SELECT c.nombre, 
       round((julianday(MIN(l.fecha_inicio)) - julianday(c.fecha_obtencion_licencia)) / 30,2) AS meses_transcurridos
FROM clientes c
INNER JOIN alquiler_coche l ON c.cliente_id = l.cliente_id
GROUP BY c.nombre
''')
resultados_q3 = cursor.fetchall()
for res in resultados_q3: 
    print(f"Nombre: {res[0]} ; Meses transcurridos aprox: {res[1]}")

####### Pregunta 5 ###############################################
print("-" * 20)
print("Pregunta 4 :\n")
cursor.execute('''
SELECT DISTINCT c.profesion
FROM clientes c
INNER JOIN alquiler_coche l ON c.cliente_id = l.cliente_id
WHERE l.marca = 'Peugeot'
''')
resultados_q4 = cursor.fetchall()
for res in resultados_q4: 
    print(res[0])

####### Pregunta 6 ###############################################
print("-" * 20)
print("Pregunta 5 :\n")
cursor.execute('''
SELECT DISTINCT c.pais_origen
FROM clientes c
INNER JOIN alquiler_coche l ON c.cliente_id = l.cliente_id
WHERE l.fecha_inicio BETWEEN '2023-06-01' AND '2023-06-30'
''')
resultados_q5 = cursor.fetchall()
for res in resultados_q5: 
    print(res[0])