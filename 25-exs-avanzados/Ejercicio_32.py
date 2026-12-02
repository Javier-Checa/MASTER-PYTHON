## Ejercicio 32 ## 

def aplanar_tupla(tupla_anidada):
    # Función recursiva para aplanar una tupla
    def aplanamiento_recursivo(tup):
        # Inicializamos una lista vacía para almacenar los 
        # elementos aplanados
        lista_aplanada = []
        # Recorremos cada elemento en la tupla
        for elemento in tup:
            # Si el elemento es una tupla
            if isinstance(elemento, tuple):
                # Llamamos recursivamente a la función de aplanamiento
                lista_aplanada.extend(aplanamiento_recursivo(elemento))
            else:
                # De lo contrario, agregamos el elemento directamente a la lista aplanada
                lista_aplanada.append(elemento)
        # Devolvemos la lista aplanada
        return lista_aplanada
        
    return aplanamiento_recursivo(tupla_anidada)

# Pruebas de verificación 
tupla_anidada1 = (5, (9, 10), ((1, 2), -1), 4)
resultado1 = aplanar_tupla(tupla_anidada1)
print("Aplanamiento de 'tupla_anidada1' :", resultado1)  

tupla_anidada2 = (1, (2, (3,5)), (("c", 2), (10,"a")), "d")
resultado2 = aplanar_tupla(tupla_anidada2)
print("Aplanamiento de 'tupla_anidada2' :", resultado2) 