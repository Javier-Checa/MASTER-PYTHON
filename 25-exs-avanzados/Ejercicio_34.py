## Ejercicio 34 ## 

def fusionar_dicc_con_operador(d1, d2, operador):
  
    # Definir la función lambda para cada operador
    if operador == '+':
        func_operador = lambda x, y: x + y
    elif operador == '-':
        func_operador = lambda x, y: x - y
    elif operador == '*':
        func_operador = lambda x, y: x * y
    else:
        raise ValueError(f"El operador {operador} no está soportado. Usa '+', '-', o '*'.")

    dict_fusionado = {}

    def es_un_numero(valor):
        """Función que permite verificar si un valor es un número"""
        return isinstance(valor, (int, float))

    # Añadimos todas las claves de d1 con sus valores iniciales
    for clave in d1:
        if not es_un_numero(d1[clave]):
            raise ValueError(f"Valor no numérico encontrado en el diccionario para la clave '{clave}': {d1[clave]}")
        dict_fusionado[clave] = d1[clave]

    # Añadir todas las claves de d2
    for clave in d2:
        if not es_un_numero(d2[clave]):
            raise ValueError(f"Valor no numérico encontrado en el diccionario para la clave '{clave}': {d2[clave]}")
        if clave in dict_fusionado:
            # Si la clave ya está en dict_fusionado, aplicamos el operador
            dict_fusionado[clave] = func_operador(dict_fusionado[clave], d2[clave])
        else:
            # De lo contrario, añadimos la clave con su valor inicial
            dict_fusionado[clave] = d2[clave]

    return dict_fusionado

# Pruebas de verificación
d1 = {'a': 1, 'b': 2, 'c': 3}
d2 = {'a': 4, 'b': 5, 'd': 6}

# Prueba con el operador '+'
resultado_suma = fusionar_dicc_con_operador(d1, d2, '+')
print("Operador '+':", resultado_suma)  # Salida esperada: {'a': 5, 'b': 7, 'c': 3, 'd': 6}

# Prueba con el operador '-'
resultado_resta = fusionar_dicc_con_operador(d1, d2, '-')
print("Operador '-':", resultado_resta)  # Salida esperada: {'a': -3, 'b': -3, 'c': 3, 'd': 6}

# Prueba con el operador '*'
resultado_multiplicacion = fusionar_dicc_con_operador(d1, d2, '*')
print("Operador '*':", resultado_multiplicacion)  # Salida esperada: {'a': 4, 'b': 10, 'c': 3, 'd': 6}

# Ejemplo con valores no numéricos (debería lanzar una excepción)
try:
    d3 = {'a': 2, 'b': 'tres', 'c': 4}
    d4 = {'a': 2, 'b': 5, 'd': -1}
    resultado_error = fusionar_dicc_con_operador(d3, d4, '+')
    print("Resultado con error:", resultado_error)
except ValueError as e:
    print("Error:", e)  # Salida esperada: "Error: Valor no numérico encontrado en d1 para la clave 'b': tres"