## Ejercicio 86

import sqlite3

####### Pregunta 1 ###############################################
# Creamos la base de datos gestion_facturas.db
conexion = sqlite3.connect('gestion_facturas.db')
cursor = conexion.cursor()

# Creamos la estructura de la tabla CLIENTES
cursor.execute('''
CREATE TABLE IF NOT EXISTS CLIENTES (
    ref_cli TEXT PRIMARY KEY,
    nom_cli TEXT,
    ciudad_cli TEXT
)
''')

# Creamos la estructura de la tabla PRODUCTOS
cursor.execute('''
CREATE TABLE IF NOT EXISTS PRODUCTOS (
    ref_prod INTEGER PRIMARY KEY,
    nom_prod TEXT,
    precio_prod REAL
)
''')

# Creamos la estructura de la tabla FACTURAS
cursor.execute('''
CREATE TABLE IF NOT EXISTS FACTURAS (
    ref_fact TEXT PRIMARY KEY,
    fecha_fact DATE,
    ref_cli TEXT,
    FOREIGN KEY(ref_cli) REFERENCES CLIENTES(ref_cli)
)
''')

# Creamos la estructura de la tabla LINEAS_FACTURAS
cursor.execute('''
CREATE TABLE IF NOT EXISTS LINEAS_FACTURAS (
    num_fact TEXT,
    ref_prod INTEGER,
    cantidad INTEGER,
    FOREIGN KEY(num_fact) REFERENCES FACTURAS(ref_fact),
    FOREIGN KEY(ref_prod) REFERENCES PRODUCTOS(ref_prod)
)
''')

# Almacenamos los datos de las distintas tablas en listas de tuplas
datos_clientes = [
    ('c101', 'Julien', 'Paris'),
    ('c201', 'Sophie', 'Rennes'),
    ('c301', 'Caroline', 'Lyon'),
    ('c401', 'Martin', 'Estrasburgo')
]

datos_productos = [
    (1, 'Crema', 22.5),
    (2, 'Pasta', 1.5),
    (3, 'Café', 3),
    (4, 'Detergente', 8.29),
    (5, 'Chocolate negro', 9.3),
    (6, 'Arroz', 5.6)
]

datos_facturas = [
    ('f101', '2023-02-15', 'c301'),
    ('f201', '2023-03-01', 'c101'),
    ('f301', '2023-03-19', 'c201'),
    ('f401', '2023-01-28', 'c301'),
    ('f501', '2023-05-30', 'c101')
]

datos_lineas_facturas = [
    ('f101', 1, 10),
    ('f101', 2, 7),
    ('f101', 3, 5),
    ('f201', 4, 10),
    ('f201', 5, 20),
    ('f301', 6, 15),
    ('f301', 3, 3),
    ('f401', 5, 4),
    ('f501', 3, None)
]

cursor.executemany('INSERT OR IGNORE INTO CLIENTES VALUES (?,?,?)', datos_clientes)
cursor.executemany('INSERT OR IGNORE INTO PRODUCTOS VALUES (?,?,?)', datos_productos)
cursor.executemany('INSERT OR IGNORE INTO FACTURAS VALUES (?,?,?)', datos_facturas)
cursor.executemany('INSERT OR IGNORE INTO LINEAS_FACTURAS VALUES (?,?,?)', datos_lineas_facturas)

conexion.commit()

####### Pregunta 2 ###############################################
consulta_Q2 = '''
SELECT DISTINCT PRODUCTOS.nom_prod
FROM CLIENTES
INNER JOIN FACTURAS ON CLIENTES.ref_cli = FACTURAS.ref_cli
INNER JOIN LINEAS_FACTURAS ON FACTURAS.ref_fact = LINEAS_FACTURAS.num_fact
INNER JOIN PRODUCTOS ON LINEAS_FACTURAS.ref_prod = PRODUCTOS.ref_prod
WHERE CLIENTES.nom_cli IN ('Sophie', 'Julien')
'''
cursor.execute(consulta_Q2)
resultado_Q2 = cursor.fetchall()
print("-"*20)
print("Pregunta 2:")
for res in resultado_Q2 : 
    print(res[0])

####### Pregunta 3 ###############################################
consulta_Q3 = '''
SELECT CLIENTES.ref_cli, CLIENTES.nom_cli
FROM CLIENTES
LEFT JOIN FACTURAS ON CLIENTES.ref_cli = FACTURAS.ref_cli
WHERE FACTURAS.ref_fact IS NULL
'''
cursor.execute(consulta_Q3)
resultado_Q3 = cursor.fetchall()
print("-"*20)
print("Pregunta 3:")
for res in resultado_Q3 : 
    print(f"Ref Cliente: {res[0]} ; Nombre Cliente: {res[1]}")


####### Pregunta 4 ###############################################
consulta_Q4 = '''
SELECT DISTINCT CLIENTES.ref_cli, CLIENTES.nom_cli
FROM CLIENTES
INNER JOIN FACTURAS ON CLIENTES.ref_cli = FACTURAS.ref_cli
WHERE FACTURAS.fecha_fact BETWEEN '2023-02-01' AND '2023-03-31'
'''
cursor.execute(consulta_Q4)
resultado_Q4 = cursor.fetchall()
print("-"*20)
print("Pregunta 4:")
for res in resultado_Q4 : 
    print(f"Ref Cliente: {res[0]} ; Nombre Cliente: {res[1]}")
####### Pregunta 5 ###############################################
consulta_Q5 = '''
SELECT * FROM PRODUCTOS
ORDER BY precio_prod ASC
'''
cursor.execute(consulta_Q5)
resultado_Q5 = cursor.fetchall()
print("-"*20)
print("Pregunta 5:")
for res in resultado_Q5 : 
    print(res)
####### Pregunta 6 ###############################################
consulta_Q6 = '''
SELECT CLIENTES.ref_cli, CLIENTES.nom_cli, SUM(PRODUCTOS.precio_prod * LINEAS_FACTURAS.cantidad) AS monto_total
FROM CLIENTES
INNER JOIN FACTURAS ON CLIENTES.ref_cli = FACTURAS.ref_cli
INNER JOIN LINEAS_FACTURAS ON FACTURAS.ref_fact = LINEAS_FACTURAS.num_fact
INNER JOIN PRODUCTOS ON LINEAS_FACTURAS.ref_prod = PRODUCTOS.ref_prod
GROUP BY CLIENTES.ref_cli
'''
cursor.execute(consulta_Q6)
resultado_Q6 = cursor.fetchall()
print("-"*20)
print("Pregunta 6:")
for res in resultado_Q6: 
    print(res)

####### Pregunta 7 ###############################################
consulta_Q7 = '''
UPDATE LINEAS_FACTURAS
SET cantidad = 15
WHERE num_fact = 'f501' AND ref_prod = 3
'''
cursor.execute(consulta_Q7)
conexion.commit()
# Verificación de la actualización
cursor.execute('SELECT * FROM LINEAS_FACTURAS WHERE num_fact = "f501" AND ref_prod = 3')
tabla_lineas_facturas_despues_modif = cursor.fetchall()
print("-"*20)
print("Pregunta 7:")
print(tabla_lineas_facturas_despues_modif[0])

####### Pregunta 8 ###############################################
consulta_Q8 = '''
SELECT AVG(precio_prod) AS precio_medio
FROM PRODUCTOS
'''
cursor.execute(consulta_Q8)
resultado_Q8 = cursor.fetchall()
print("-"*20)
print("Pregunta 8:")
print("Precio medio:", resultado_Q8[0][0])

####### Pregunta 9 ###############################################
consulta_Q9 = '''
UPDATE PRODUCTOS
SET precio_prod = round(precio_prod * 1.05, 2)
'''
cursor.execute(consulta_Q9)
conexion.commit()

# Verificamos si los precios de los productos han aumentado un 5%
cursor.execute('SELECT * FROM PRODUCTOS')
tabla_productos_despues_modif = cursor.fetchall()
print("-"*20)
print("Pregunta 9:")
for res in tabla_productos_despues_modif : 
    print(res)

# Cerramos la conexión
conexion.close()