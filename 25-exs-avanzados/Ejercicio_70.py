## Ejercicio 70 ## 

import numpy as np

def f(x, y):
    """Función a optimizar"""
    return x**2 + y**2

def gradiente_f(x, y):
    """Función que retorna el gradiente de f"""
    return np.array([2*x, 2*y])

def resolverProblemaOptim(x_inicial, y_inicial, tasa_aprendizaje, tolerancia, max_iter):
    # Inicialización de las variables x e y para utilizarlas
    # en el algoritmo de descenso de gradiente
    x, y = x_inicial, y_inicial
    
    # Implementación del algoritmo de descenso de gradiente
    # Iteramos un máximo de max_iter veces
    for i in range(max_iter):
        # cálculo del gradiente de f
        grad_f = gradiente_f(x, y)
        
        # Actualización de las variables 
        x_nuevo = x - tasa_aprendizaje * grad_f[0]
        y_nuevo = y - tasa_aprendizaje * grad_f[1]
        
        # Aplicación de la restricción x + y = 10
        y_nuevo = 10 - x_nuevo
        
        # Verificamos si el algoritmo converge verificando si estamos por debajo de
        # la tolerancia
        if np.sqrt((x_nuevo - x)**2 + (y_nuevo - y)**2) < tolerancia:
            # Si estamos por debajo de la tolerancia, retornamos
            # los valores de x e y encontrados
            return x_nuevo, y_nuevo
        
        # Actualizamos x e y para la siguiente iteración
        x, y = x_nuevo, y_nuevo
    
    print('Se alcanzó el número máximo de iteraciones sin convergencia.')
    return x, y

# Pruebas de verificación
x_inicial = 3
y_inicial = 7
tasa_aprendizaje = 0.1
tolerancia = 1e-6
max_iter = 500

x_minimo, y_minimo = resolverProblemaOptim(x_inicial, y_inicial, tasa_aprendizaje, tolerancia, max_iter)
print(f"Los valores x e y que minimizan la función f(x,y) son: (x,y) = ({x_minimo},{y_minimo})")