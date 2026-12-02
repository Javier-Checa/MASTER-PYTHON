## Ejercicio 30 ##

def sumaValoresLst(L_anidado):

    def suma_recursiva(lst):
        """Función recursiva para calcular la suma de una lista"""
        total = 0
        for elemento in lst:
            if isinstance(elemento, list):
                total += suma_recursiva(elemento)
            elif isinstance(elemento, (int, float)):
                total += elemento
            else:
                raise ValueError(f"La lista contiene un valor no numérico: {elemento}")
        return total
    return suma_recursiva(L_anidado)

# Pruebas de verificación
L1 = [3,5,[4],[1, [2,9]], [3,[[4]]]]
print("Suma de los valores de la lista L1 : ", sumaValoresLst(L1))

L2 = [1,2,3, [4,[5,6]], [7,-1]]
print("Suma de los valores de la lista L2 : ", sumaValoresLst(L2))