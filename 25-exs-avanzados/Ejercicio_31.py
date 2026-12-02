## Ejercicio 31 ## 

def agrupar_elementos_contiguos(L):
    # Verificamos si la lista L está vacía
    if not L:
        return []
    # Creamos una lista vacía que contendrá los grupos
    # de elementos contiguos
    lista_grupo = []
    # Inicializamos el primer grupo con el primer elemento de la lista
    grupo_actual = [L[0]]
    # Recorremos los elementos de la lista L desde el segundo elemento
    for elemento in L[1:]:
        # Si el elemento es idéntico al último elemento del grupo actual, 
        # lo agregamos al grupo actual
        if elemento == grupo_actual[-1]:
            grupo_actual.append(elemento)
        else:
            # De lo contrario, añadimos el grupo actual a la lista de grupos y 
            # comenzamos un nuevo grupo
            lista_grupo.append(grupo_actual)
            grupo_actual = [elemento]
            
    # Añadimos el último grupo a la lista de grupos
    lista_grupo.append(grupo_actual)
    # Devolvemos la lista de grupos de elementos contiguos
    return lista_grupo

# Pruebas de verificación
L1 = [1, 1, 2, 3, 3, 3, 4, 6]
resultado1 = agrupar_elementos_contiguos(L1)
print(resultado1)  

L2 = [2, 3, 9, -1, 8, 8, "a", "a", "b", 2]
resultado2 = agrupar_elementos_contiguos(L2)
print(resultado2)  
