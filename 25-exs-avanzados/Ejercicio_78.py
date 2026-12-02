## Ejercicio 78 ## 

import numpy as np

class Matriz:
    def __init__(self, datos): 
        # Conversión de los datos a una matriz NumPy
        self.datos = np.array(datos)
    def __repr__(self):
        # Representación de una instancia de la clase en forma de cadena
        return str(self.datos)
    def tamano(self): 
        # Cálculo del tamaño de una matriz NumPy
        return self.datos.shape
    def transponer(self): 
        # Cálculo de la transpuesta
        return Matriz(self.datos.T)
    def __mul__(self, matriz):
        # Verificamos si "matriz" es una instancia de la clase Matriz
        if isinstance(matriz, Matriz):
            # Si es así, verificamos si el producto matricial es posible
            if self.tamano()[1] != matriz.tamano()[0]:
                # Mostramos un error si no es posible
                raise ValueError("La multiplicación entre las dos matrices es imposible")
            # De lo contrario, retornamos el resultado del producto matricial
            return Matriz(np.matmul(self.datos, matriz.datos))
        # Si "matriz" no es una instancia de la clase Matriz
        else:
            # Mostramos un error
            raise ValueError("La operación debe realizarse entre dos instancias de la clase Matriz")
    def aplanar(self):
        # Aplanamos la matriz NumPy
        return self.datos.flatten()

# Ejemplos de pruebas / Casos de uso
# Creación de instancias de la clase Matriz
A = Matriz([[1, 2], [3, 4], [5, 6]])
B = Matriz([[1, 2, 3], [3, 4, 5]])
# Mostrar la representación de las instancias A y B
print("A =\n", A)
print("B =\n", B)
print("-"*10)
# Cálculo del tamaño de las matrices A y B
print("Tamaño A:", A.tamano())
print("Tamaño B:", B.tamano())
print("-"*10)
# Calculamos la transpuesta de B
B_t = B.transponer()
print("Transpuesta de B:\n", B_t)
print("-"*10)
# Calculamos el producto matricial entre A y B
producto = A * B
print("A*B:\n", producto)
print("-"*10)
# Calculamos la matriz D
D = Matriz([[[0], [4], [6]]])
print("Tamaño D:", D.tamano())
D_aplanada = D.aplanar()
print("Tamaño D aplanada:", D_aplanada)