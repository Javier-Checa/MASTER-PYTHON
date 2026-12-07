# Ejercicio 15 #

def buscaSecuencia(L, suma_objetivo):
    ## permite almacenar la suma (como clave) de las diferentes secuencias
    ## recorridas y los índices de la secuencia (como valores)
    suma_map_dict = {0: [-1]}
    ## doble asignación
    suma_actual, resultados = 0, []

    for i, num in enumerate(L):
        ## añadir el elemento actual num a la suma actual
        suma_actual += num
        suma_seq_tmp = suma_actual - suma_objetivo
        # verificar si suma_seq_tmp ya está en el diccionario suma_map_dict
        if suma_seq_tmp in suma_map_dict:
            for ind_inicio in suma_map_dict[suma_seq_tmp]:
                resultados.append(tuple(range(ind_inicio + 1, i + 1)))
        # añadir el índice actual a la lista de índices para la clave suma_actual : 
        # se distinguen dos casos: 
        # si la clave suma_actual existe en suma_map_dict, en ese caso simplemente hay que añadir
        # el índice a la clave suma_actual
        if suma_actual in suma_map_dict:
            suma_map_dict[suma_actual].append(i)
        # de lo contrario, crear un nuevo elemento con la clave suma_actual y una lista
        # que contenga el índice actual como valor
        else:
            suma_map_dict[suma_actual] = [i]
    
    if not resultados:
        return "No se ha encontrado ninguna secuencia"
    ## mostrar una tupla si solo hay una secuencia
    ## de lo contrario, una lista de tuplas
    return resultados if len(resultados) > 1 else resultados[0]

# Pruebas de verificación
print(buscaSecuencia([3, 0, 10, 0, 12, 4], 25))       
print(buscaSecuencia([-1, 2, 0], 20))                
print(buscaSecuencia([-4, 1, 9, 10, -1, 2], 9))      