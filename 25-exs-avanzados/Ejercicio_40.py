## Ejercicio 40 ## 

def ordenarCola(file_espera):
    # implementamos el algoritmo de ordenación por inserción
    # recorremos todos los índices de la lista de tuplas
    for i in range(1, len(file_espera)):
        # seleccionamos el cliente en la posición i
        # en la cola de espera
        tup_cliente = file_espera[i]
        # almacenamos la posición anterior (i-1)
        idx_anterior = i - 1
        # comparamos primero el orden de prioridad, luego la hora de llegada
        # si el orden de prioridad es el mismo.
        # file_espera[idx_anterior][1] = Corresponde al orden de prioridad del cliente
        # en la posición anterior
        # file_espera[idx_anterior][0] = Corresponde a la hora del cliente
        # en la posición anterior
        while idx_anterior >= 0 and (file_espera[idx_anterior][1] > tup_cliente[1] or 
                                      (file_espera[idx_anterior][1] == tup_cliente[1] 
                                       and file_espera[idx_anterior][0] > tup_cliente[0])):
            file_espera[idx_anterior + 1] = file_espera[idx_anterior]
            idx_anterior -= 1
        file_espera[idx_anterior + 1] = tup_cliente
    return file_espera

# Pruebas de verificación
file_espera1 = [(736,5), (745,3), (1102,6), (657,3), (701,1), (641,2)]
file_espera2 = [(1145,3), (1145,1), (1030,2)]

print(ordenarCola(file_espera1))
print(ordenarCola(file_espera2))