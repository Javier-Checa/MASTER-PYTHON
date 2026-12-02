# Ejercicio 17 #

def concatDicc(*d, metodo):
    # Primero, debemos verificar si el método especificado
    # en los parámetros es correcto
    if metodo not in ['min', 'max']:
        # si no, mostrar un mensaje de error
        raise ValueError("El método debe ser 'min' o 'max'")

    diccionario_concatenado = {}

    # para cada diccionario en d
    for d_tmp in d:
        # recorrer cada clave y valor en el diccionario d_tmp
        for clave, valor in d_tmp.items():
            # si la clave ya está almacenada en el diccionario concatenado
            if clave in diccionario_concatenado:
                if metodo == 'min':
                    # tomamos el valor más pequeño
                    diccionario_concatenado[clave] = min(diccionario_concatenado[clave], valor)
                elif metodo == 'max':
                    # tomamos el valor más grande
                    diccionario_concatenado[clave] = max(diccionario_concatenado[clave], valor)
            else:
                # Si la clave no existe en diccionario_concatenado
                # => agregar el elemento en cuestión
                diccionario_concatenado[clave] = valor

    return diccionario_concatenado

# Pruebas de verificación
print(concatDicc({1: 15, 3: 35}, {2: 100, 3: 10}, metodo='max'))  
print(concatDicc({1: 15, 3: 35}, metodo='max'))          
print(concatDicc({"a": 15, "c": 35}, {"b": 100, "c": 10}, metodo='min'))