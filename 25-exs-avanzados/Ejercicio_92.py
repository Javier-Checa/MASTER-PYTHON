## Ejercicio 92

import threading

def suma_cuadrados_threading(lista_numeros, num_segmentos):
    if num_segmentos > len(lista_numeros):
        raise ValueError("El número de segmentos debe ser menor que el tamaño de la lista de números")
    
    # Inicializamos un candado para proteger el acceso al cálculo de la suma total
    # de los cuadrados
    candado = threading.Lock()
    
    # Inicializamos una variable para almacenar la suma total de los cuadrados
    suma_total_cuadrados = 0
    
    def suma_total_cuadrados(seg, res, idx):
        """Función que nos permite calcular la suma de los cuadrados de un segmento de la lista."""
        suma = sum(x**2 for x in seg)
        with candado:
            res[idx] = suma
    
    # Dividimos la lista en segmentos
    longitud_segmento = len(lista_numeros) // num_segmentos
    segmentos = [lista_numeros[i * longitud_segmento:(i + 1) * longitud_segmento] for i in range(num_segmentos)]
    # Agregamos los números restantes al último segmento
    segmentos[-1].extend(lista_numeros[num_segmentos * longitud_segmento:])
    
    # Inicializamos una lista que contendrá la lista de threads
    resultados = [0] * num_segmentos
    
    # Creamos e iniciamos los threads
    threads = []
    for i in range(num_segmentos):
        # Inicializamos un thread
        thread = threading.Thread(target=suma_total_cuadrados, args=(segmentos[i], resultados, i))
        # Agregamos este thread a la lista de threads
        threads.append(thread)
        # Iniciamos este thread
        thread.start()
    
    # Esperamos a que los threads finalicen 
    for thread in threads:
        thread.join()
    
    # Calculamos la suma total de las sub-sumas calculadas por cada thread
    suma_total_cuadrados = sum(resultados)

    return suma_total_cuadrados

lista_numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
num_segmentos = 4
suma_cuadrados_threading(lista_numeros, num_segmentos)