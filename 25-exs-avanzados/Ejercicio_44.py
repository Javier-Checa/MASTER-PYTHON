## Ejercicio 44 ## 

def subListaDFS(L):
    def algoritmo_busqueda_profundidad(idx, lista_actual):
        """ 
        Función recursiva que permite aplicar el algoritmo DFS para la búsqueda
        de sublistas
        """
        # Añadir a la lista final la lista actual encontrada
        lista_final.append(lista_actual)
        
        # Explorar cada elemento restante
        for j in range(idx, len(L)):
            # Incluir L[i] en la sublista actual y continuar la recursión
            algoritmo_busqueda_profundidad(j + 1, lista_actual + [L[j]])

    lista_final = []
    # hacer una llamada recursiva
    algoritmo_busqueda_profundidad(0, [])
    # devolver la lista final 
    return lista_final

# Pruebas de verificación
L1 = [1, 2, 3]
L2 = [5, 8]
L3 = []
L4 = [1, 2, [3, 4]]

print(subListaDFS(L1)) 
print(subListaDFS(L2))
print(subListaDFS(L3))  
print(subListaDFS(L4))  