## Ejercicio 93

import threading
import random

# Establecemos el número de boletos a vender
num_boletos = 10
# Creamos una lista de boletos disponibles donde cada elemento representa
# un número de boleto 
# (es completamente posible generar aleatoriamente el número del boleto con el módulo random)
boletos_disponibles = [i for i in range(1000, num_boletos + 1000)]

# Suponemos que hay 13 clientes potenciales que intentan comprar boletos
num_clientes = 13
clientes_id = [i for i in range(5000, num_clientes + 5000)]

# Inicializamos un candado para asegurarnos de que los boletos no se vendan 
# varias veces al mismo cliente (para limitar la reventa de boletos por terceros)
candado = threading.Lock()

# Inicializamos un diccionario vacío para almacenar y asociar cada cliente 
# con el número del boleto comprado
clientes_boletos_vendidos = {}

def comprar_boleto(cliente_id):
    with candado:
        # Si hay boletos disponibles y el cliente aún no ha comprado un boleto
        if boletos_disponibles and cliente_id not in clientes_boletos_vendidos:
            # Le vendemos un boleto
            boleto = boletos_disponibles.pop(0)
            # Luego lo registramos en la lista de clientes que ya han comprado un boleto
            clientes_boletos_vendidos[cliente_id] = boleto
            print(f"El cliente n°{cliente_id} compró el boleto n°{boleto}. Boletos restantes: {boletos_disponibles}")
        # Si el cliente ya está en la lista de clientes que han comprado un boleto
        elif cliente_id in clientes_boletos_vendidos:
            print(f"El cliente n°{cliente_id} ya compró un boleto. (n°{clientes_boletos_vendidos[cliente_id]}).")
        # De lo contrario
        else:
            print(f"El cliente n°{cliente_id} no pudo comprar un boleto. No hay más boletos disponibles.")

# Creamos una lista vacía que contendrá los threads
threads = []
# Para cada cliente
for id_cli in clientes_id:
    # Inicializamos un thread 
    thread = threading.Thread(target=comprar_boleto, args=(id_cli,))
    # Agregamos este 'thread' a la lista de 'threads'
    threads.append(thread)
    # Iniciamos este thread
    thread.start()

# Esperamos a que todos los threads finalicen
for thread in threads:
    thread.join()

print("Fin de la venta de boletos.")
print("Boletos vendidos:", clientes_boletos_vendidos)