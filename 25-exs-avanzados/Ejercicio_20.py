# Ejercicio 20

def aplanarDicc(d):
    # inicialización del diccionario final
    dict_aplanado = {}

    def aplanar(dict_actual, ruta_tup_actual):
        """
        Función recursiva que permite aplanar un diccionario
        """
        ## verificar si dict_actual es
        ## un diccionario
        if isinstance(dict_actual, dict):
            for clave, valor in dict_actual.items():
                # Construir la nueva ruta agregando la clave
                # a la ruta actual
                nueva_ruta_tup = ruta_tup_actual + (clave,)
                # Llamar recursivamente si el valor es un diccionario
                aplanar(valor, nueva_ruta_tup)
        else:
            # Si el valor no es un diccionario (sin diccionarios anidados)
            # agregamos el elemento (ruta_tup_actual, dict_actual).
            # sabiendo que dict_actual en este caso corresponde al valor asociado
            # a la ruta actual después de la llamada recursiva aplanar(valor, nueva_ruta_tup)
            dict_aplanado[ruta_tup_actual] = dict_actual

    # Llamada a la función para aplanar el diccionario d
    aplanar(d, ())

    return dict_aplanado

# Pruebas de verificación
print(aplanarDicc({"a": 2, "b": 7, "c": {"d": 3, "e": 2}}))
print(aplanarDicc({"a": [1, 4], "b": {"x": [2, 4]}, "c": [1, [2, 4]]}))