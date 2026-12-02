## Ejercicio 84

import sqlite3

# Nos conectamos a la base de datos 'location.db'
conexion = sqlite3.connect('location.db')
cursor = conexion.cursor()

####### Pregunta 1 ###############################################
cursor.execute("SELECT * FROM alquiler_coche WHERE marca = 'Peugeot'")
alquiler_peugeot = cursor.fetchall()

print("Alquileres de coches de la marca 'Peugeot': ")
for l in alquiler_peugeot:
    print(l)
print("-"*20)

####### Pregunta 2 ###############################################
cursor.execute("""
    SELECT SUM(costo_total) 
    FROM alquiler_coche 
    WHERE fecha_inicio >= '2023-06-01' AND fecha_fin <= '2023-06-30'
""")
suma_total_costo_junio2023 = cursor.fetchone()[0]

print(f"La suma total de los costos de alquiler para Junio 2023 es: {suma_total_costo_junio2023} euros")
print("-"*20)

####### Pregunta 3 ###############################################
cursor.execute("SELECT COUNT(*) FROM alquiler_coche WHERE strftime('%Y', fecha_inicio) >= '2021'")
num_alquileres_desde_2021 = cursor.fetchone()[0]

print(f"El número de alquileres desde el año 2021: {num_alquileres_desde_2021}")
print("-"*20)

####### Pregunta 4 ###############################################
# Obtener las diferentes marcas de coches alquilados
cursor.execute("SELECT DISTINCT marca FROM alquiler_coche")
marcas_diferentes_alquiladas = cursor.fetchall()

print("Las diferentes marcas de coches alquilados son:")
for marca in marcas_diferentes_alquiladas:
    print(marca[0])
print("-"*20)

####### Pregunta 5 ###############################################
# Agrupar por client_id para obtener el costo total de alquiler por client_id en un período dado
cursor.execute("""
    SELECT cliente_id, SUM(costo_total) AS total_cost
    FROM alquiler_coche
    WHERE fecha_inicio BETWEEN '2023-01-01' AND '2023-12-31'
    GROUP BY cliente_id
    ORDER BY total_cost DESC
    LIMIT 3;
""")
top_3_clientes_costo = cursor.fetchall()

print("Los tres clientes que han pagado el costo más alto son:")
for cliente in top_3_clientes_costo:
    print(cliente[0])

# Cerramos la conexión
conexion.close()