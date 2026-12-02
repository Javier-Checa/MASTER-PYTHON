# Ejercicio 19 #

def rutaValorDict(d, valor):
    ## la lista donde vamos a almacenar las rutas que permiten
    ## acceder al valor buscado
    rutas_tup_clave = []

    # Función recursiva para buscar el valor
    def buscar(d, valor, ruta_actual):
        """
        Función recursiva que permite encontrar la ruta
        del valor buscado
        El parámetro d en esta función podría ser una
        lista o un diccionario.
        """
        ## si d es un diccionario
        if isinstance(d, dict):
            ## recorrer todas las claves y valores del
            ## diccionario d
            for clave, val in d.items():
                # agregar la clave actual a la ruta
                nueva_ruta = ruta_actual + (clave,)
                # verificar si el valor actual recorrido
                # corresponde al valor buscado
                if val == valor:
                    rutas_tup_clave.append(nueva_ruta)
                else:
                    # Si el valor actual es un diccionario
                    # hacer una llamada recursiva 
                    buscar(val, valor, nueva_ruta)
        ## si d es una lista
        elif isinstance(d, list):
            ## recorrer cada elemento de la lista
            for idx, val in enumerate(d):
                # agregar el índice del elemento recorrido
                # a la ruta actual
                nueva_ruta = ruta_actual + (idx,)
                # verificar si encontramos el valor buscado
                if val == valor:
                    ## si es así, agregar la ruta encontrada 
                    rutas_tup_clave.append(nueva_ruta)
                else:
                    ## Si el valor actual es una lista (es decir, una sublista de valores)
                    # hacer una llamada recursiva 
                    buscar(val, valor, nueva_ruta)

    # Iniciar la búsqueda del valor
    # en el diccionario d
    buscar(d, valor, ())

    # Si se encontraron rutas
    if rutas_tup_clave:
        # devolver esas rutas
        return rutas_tup_clave
    # de lo contrario, mostrar un mensaje de error
    else:
        raise ValueError(f"El valor buscado {valor} no existe en el diccionario de entrada.")

# Pruebas de verificación
print(rutaValorDict({"a": 2, "b": 7, "c": {"d": 3, "e": 2}}, 2))
print(rutaValorDict({"a": [1, 4], "b": {"x": [2, 4]}, "c": [1, [2, 4]]}, 4))
print(rutaValorDict({1: "a", 2: "abc", 4: ["abc", "d"]}, "abc"))
print(rutaValorDict({1: "a", 2: "abc", 4: ["abc", "d"]}, "b"))