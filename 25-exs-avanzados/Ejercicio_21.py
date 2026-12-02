# Ejercicio 21 #

def concat_sublista(lst):
    """
    Esta función permite concatenar las sublistas de una lista.
    ([[1,2], {'a' : 2}, [3]]) => [[1,2,3], {'a':2}]
    Y
    Elimina las listas anidadas que tienen un solo elemento
    ([[1,2,3]] => [1,2,3])
    """
    ## inicialización de dos listas
    resultado,tmp_lst = [],[]
    ## para cada elemento en lst
    for elemento in lst:
        # si este elemento es una lista
        if isinstance(elemento,list):
            # lo añadimos a la lista temporal
            # que contendrá la concatenación de las sublistas
            tmp_lst += elemento
        # de lo contrario, lo agregamos directamente al resultado final
        else:
            resultado.append(elemento)
    # si la lista tmp_lst no está vacía
    if tmp_lst :
        # la añadimos al resultado final
        resultado.append(tmp_lst)

    # si la lista final contiene una sola lista (una lista de una lista)
    # => eliminar la anidación
    # si existen varios elementos
    # => devolver el resultado directamente
    return resultado[0] if len(resultado) == 1 else resultado

def concatDiccV2(*d):
    # inicialización del diccionario final
    concat_dict = {}

    # para cada diccionario ingresado como entrada
    # de la función
    for dictionnaire in d:
        # para cada (clave,valor) del diccionario recorrido
        for clave, valor in dictionnaire.items():
            # si la clave ya existe en el diccionario que va a
            # contener la concatenación
            if clave in concat_dict:
                # si el valor de esta clave no es de tipo "list"
                if not isinstance(concat_dict[clave], list):
                    # es necesario convertirlo en "list" para agregar
                    # el otro valor correspondiente a la misma clave fácilmente
                    concat_dict[clave] = [concat_dict[clave]]
                # añadimos el nuevo valor correspondiente a la misma clave
                # a la lista de valores existentes
                concat_dict[clave].append(valor)            
            # si la clave no existe en el diccionario concat_dict
            else:
                # y si el valor asociado a esta clave es una lista
                if isinstance(valor,list):
                    # es necesario anidarlo en una lista
                    concat_dict[clave] = [valor]
                # de lo contrario, agregamos el valor directamente
                else:
                    concat_dict[clave] = valor

    # recorrer los elementos de concat_dict
    for clave,valor in concat_dict.items():
        # si el valor asociado a la clave es una lista
        if isinstance(valor,list):
            # verificar si existe la posibilidad de concatenar las sublistas
            concat_dict[clave] = concat_sublista(valor)
    return concat_dict

# Pruebas de verificación
print(concatDiccV2({'a': 2}, {'a': 4, 'b': 8}))
print(concatDiccV2({'a': [1, 2]}, {'b': {'a': 2}}, {'a': 3}))
print(concatDiccV2({2: [1]}, {2: [3, 5]}))
print(concatDiccV2({'x': [0, 1]}, {'x': {'y': 1}}, {'x': [3]}))