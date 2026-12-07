# Ejercicio 18 #

def invertirIndiceDicc(d):
    dict_final = {}
    
    # para cada elemento en el diccionario d
    # pasado como parámetro
    for idx, cadena in d.items():
        # transformar la cadena de caracteres en palabras
        lista_palabras = cadena.split()
        # para cada palabra en la lista de palabras
        for palabra in lista_palabras:
            if palabra not in dict_final:
                # Si la palabra no existe, agregamos un nuevo elemento
                # en el diccionario final
                dict_final[palabra] = [idx]
            else:
                # Si la palabra ya ha sido agregada al diccionario final
                # => solo agregamos el índice a la lista de índices
                # asociado a la palabra
                dict_final[palabra].append(idx)
    
    return dict_final

# Pruebas de verificación
print(invertirIndiceDicc({1: 'fresa kiwi plátano', 2: 'fresa plátano'}))  
print(invertirIndiceDicc({3: 'abc rfd pmg', 9: 'pmg a'}))