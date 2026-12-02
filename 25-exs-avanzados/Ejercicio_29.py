## Ejercicio 29 ##

def operacionListaV2(tup_lst):
    
    def salario_tag(salario):
        """
        Esta función permite segmentar el salario en
        tres categorías
        """
        if salario <= 1800:
            return 'rango_bajo'
        elif 1801 <= salario <= 3400:
            return 'rango_medio'
        else:
            return 'rango_alto'

    ## definimos el orden de clasificación de las etiquetas
    orden_clasificacion_salario_tag =  ["rango_bajo","rango_medio","rango_alto"]
    ## definimos un mapeo del orden de clasificación con un diccionario que contiene {categoría : índice de prioridad}
    mapa_prioridad = {categoria: indice_prioridad for indice_prioridad, categoria in enumerate(orden_clasificacion_salario_tag)}

    # añadimos la etiqueta de salario a cada tupla en la lista
    tup_lst_con_tag = list(map(lambda x: x + (salario_tag(x[4]),), tup_lst))

    ## ordenar en orden ascendente
    tup_lst_con_tag_ordenado = sorted(tup_lst_con_tag, key= lambda categoria: (categoria[0],mapa_prioridad[categoria[5]]))

    # calculamos el salario medio
    salario_promedio = sum(map(lambda x: x[4], tup_lst_con_tag)) / len(tup_lst_con_tag)

    # calculamos la edad media
    edad_promedio = sum(map(lambda x: x[2], tup_lst_con_tag)) / len(tup_lst_con_tag)

    # las diferentes funciones existentes en la entrada de la función
    funciones = set(map(lambda x: x[3], tup_lst_con_tag))

    # Mostrar la información sobre todas las personas 
    # después de aplicar las diferentes operaciones
    for pers in tup_lst_con_tag_ordenado:
        print(pers)
        
    print("\n")
    print("Salario promedio : {:.2f} ".format(salario_promedio))
    print("Edad promedio : {:.2f}".format(edad_promedio))
    print("Las funciones :", funciones)

## Pruebas de verificación
tup_lst = [
    ('jacques', 'deforest', 37, 'comercial', 2700),
    ('emilie', 'dujardin', 45, 'gerente', 3500),
    ('francois', 'duparc', 29, 'técnico', 1950),
    ('jacques', 'piette', 25, 'director marketing', 1750),
    ('julie', 'lambarchie', 23, 'cajera', 1500),
    ('baptiste', 'bachel', 51, 'director', 5000)
]

# Llamada a la función con la lista de tuplas
operacionListaV2(tup_lst)