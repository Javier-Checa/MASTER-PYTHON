## Ejercicio 91

import threading

def ordenarColaV2(cola_espera):
    # si la cola de espera contiene un solo elemento
    # o está vacía
    if len(cola_espera) <= 1:
        # devolvemos la misma lista
        # ya que por definición no hay nada que ordenar
        return cola_espera

    def algo_orden_fusion(lista_izq, lista_der):
        """
        Función que implementa el ordenamiento por fusión
        """
        # inicialización de la lista que contendrá el 
        # resultado final ordenado
        lista_final_ordenada = []
        # inicialización de dos índices idx_izq e idx_der
        idx_izq = idx_der = 0
        # mientras los índices idx_izq e idx_der sean menores 
        # respectivamente a las listas lista_izq y lista_der
        while idx_izq < len(lista_izq) and idx_der < len(lista_der):
            if (lista_izq[idx_izq][1] < lista_der[idx_der][1]) or \
               (lista_izq[idx_izq][1] == lista_der[idx_der][1] and 
                lista_izq[idx_izq][0] <= lista_der[idx_der][0]):
                
                lista_final_ordenada.append(lista_izq[idx_izq])
                idx_izq += 1
            else:
                lista_final_ordenada.append(lista_der[idx_der])
                idx_der += 1

        return lista_final_ordenada + lista_izq[idx_izq:] + lista_der[idx_der:]

    def ordenar_threading(lst, res, idx):
        """Función que permite ordenar una lista usando un thread y almacenar el resultado"""
        res[idx] = ordenarColaV2(lst)

    # Dividimos la lista en dos mitades
    mitad_cola_espera = len(cola_espera) // 2
    mitad_izq = cola_espera[:mitad_cola_espera]
    mitad_der = cola_espera[mitad_cola_espera:]

    # Inicializamos una lista para almacenar los resultados de ambos threads
    resultados = [None, None]

    # Creamos dos threads: un thread para la mitad izquierda y otro para la mitad derecha
    thread_orden_izq = threading.Thread(target=ordenar_threading, args=(mitad_izq, resultados, 0))
    thread_orden_der = threading.Thread(target=ordenar_threading, args=(mitad_der, resultados, 1))

    # Iniciamos los dos threads
    thread_orden_izq.start()
    thread_orden_der.start()

    # Esperamos a que los threads finalicen
    thread_orden_izq.join()
    thread_orden_der.join()

    mitad_izq_ordenada = resultados[0]
    mitad_der_ordenada = resultados[1]

    # Fusionamos las mitades izquierda y derecha después de haber sido ordenadas
    return algo_orden_fusion(mitad_izq_ordenada, mitad_der_ordenada)

# Pruebas de verificación
cola_espera1 = [(736, 5), (745, 3), (1102, 6), (657, 3), (701, 1), (641, 2)]
cola_espera2 = [(1145, 3), (1145, 1), (1030, 2)]

print(ordenarColaV2(cola_espera1))  
print(ordenarColaV2(cola_espera2)) 