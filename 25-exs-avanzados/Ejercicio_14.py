## Ejercicio 14 ##

def concatIntervalCruzadosYAdy(lista_tuplas):
    # Verificamos la coherencia de cada tupla
    for tupla in lista_tuplas:
        if tupla[0] > tupla[1]:
            raise ValueError(f"El intervalo {tupla} presenta un error.")

    # Ordenamos las tuplas según el primer elemento 
    lista_tuplas.sort(key=lambda x: x[0])
    
    # Inicialización de la lista que contendrá los intervalos
    # concatenados
    concat_intervalos = []

    # Señalar el primer intervalo como punto de partida
    # de la concatenación 
    intervalo_actual = lista_tuplas[0]


    # Agregar el intervalo actual
    concat_intervalos.append(intervalo_actual)

    return concat_intervalos

# Pruebas de verificación
print(concatIntervalCruzadosYAdy([(1, 3), (2, 5)]))         
print(concatIntervalCruzadosYAdy([(-1, 3), (1, 5), (3, 8)]))  
print(concatIntervalCruzadosYAdy([(-1, 3), (1, 5), (10, 15)]))  
print(concatIntervalCruzadosYAdy([(3, 1), (1,2)]))  