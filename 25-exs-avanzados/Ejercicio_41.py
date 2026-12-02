## Ejercicio 41 ## 

def ordenarColaV2(file_espera):
    # si la cola de espera contiene un solo elemento
    # o está vacía
    if len(file_espera) <= 1:
        # devolvemos la misma lista
        # porque por definición no hay nada que ordenar
        return file_espera

    def algoritmo_orden_fusion(lista_izquierda, lista_derecha):
        """
        Función que implementa la ordenación por fusión
        """
        # inicializamos la lista que contendrá el 
        # resultado final ordenado
        lista_final_ordenada = []
        # inicialización de dos índices idx_izquierda y idx_derecha
        idx_izquierda = idx_derecha = 0
        # mientras los índices idx_izquierda y idx_derecha sean menores 
        # respectivamente a las listas lista_izquierda y lista_derecha
        while idx_izquierda < len(lista_izquierda) and idx_derecha < len(lista_derecha):
            if (lista_izquierda[idx_izquierda][1] < lista_derecha[idx_derecha][1]) or \
               (lista_izquierda[idx_izquierda][1] == lista_derecha[idx_derecha][1] and 
                lista_izquierda[idx_izquierda][0] <= lista_derecha[idx_derecha][0]):
                
                lista_final_ordenada.append(lista_izquierda[idx_izquierda])
                idx_izquierda += 1
            else:
                lista_final_ordenada.append(lista_derecha[idx_derecha])
                idx_derecha += 1

        return lista_final_ordenada + lista_izquierda[idx_izquierda:] + lista_derecha[idx_derecha:]

    # Dividimos la lista en dos mitades
    medio_file_espera = len(file_espera) // 2
    # print(medio_cola_espera)
    mitad_izquierda = file_espera[:medio_file_espera]
    mitad_derecha = file_espera[medio_file_espera:]

    # Ordenamos cada mitad recursivamente
    mitad_izquierda_ordenada = ordenarColaV2(mitad_izquierda)
    mitad_derecha_ordenada = ordenarColaV2(mitad_derecha)

    # Fusionamos las mitades izquierda y derecha después de ordenarlas
    return algoritmo_orden_fusion(mitad_izquierda_ordenada, mitad_derecha_ordenada)

# Pruebas de verificación
file_espera1 = [(736, 5), (745, 3), (1102, 6), (657, 3), (701, 1), (641, 2)]
file_espera2 = [(1145, 3), (1145, 1), (1030, 2)]

print(ordenarColaV2(file_espera1))  
print(ordenarColaV2(file_espera2)) 