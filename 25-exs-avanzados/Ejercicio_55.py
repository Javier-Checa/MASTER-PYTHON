## Ejercicio 55 ## 

import numpy as np  

def metodo_euler(f, y0, t0, h, n_pasos):
    # Inicializamos la lista de valores de t con el valor inicial t0
    t_valores = [t0] 
    # Inicializamos la lista de valores de y con el valor inicial y0
    y_valores = [y0] 
    # Definimos la variable t al valor inicial t0
    t = t0 
    # Definimos la variable y al valor inicial y0
    y = y0 
    
    for _ in range(n_pasos):  # Bucle para n_pasos pasos
        # Calculamos el nuevo valor de y utilizando el método de Euler
        y = y + h * f(t, y) 
        # Incrementamos t en h
        t = t + h 
        # Agregamos el nuevo valor de t a la lista t_valores
        t_valores.append(t) 
        # Agregamos el nuevo valor de y a la lista y_valores
        y_valores.append(y)
    # Devolvemos las listas de valores de t y y
    return t_valores, y_valores 

# Definimos la función derivada
def f(t, y):
    return -2 * y  # Función derivada de la ecuación diferencial dy/dt = -2y

# Parámetros
y0 = 1       # Condición inicial para y
t0 = 0       # Punto inicial para t
h = 0.1      # Paso de tiempo para la aproximación de Euler
n_pasos = 10  # Número de pasos de tiempo a calcular

# Resolución de la ecuación diferencial
# Llamamos al método de Euler para resolver la ecuación diferencial
t_valores, y_valores = metodo_euler(f, y0, t0, h, n_pasos)  

# Mostramos los valores
for t, y in zip(t_valores, y_valores): 
    print(f"t = {t:.2f}, y = {y:.4f}") 







# Parámetros
y0 = 1       # Condición inicial para y
t0 = 0       # Punto inicial para t
h = 0.1      # Paso de tiempo para la aproximación de Euler
n_pasos = 10  # Número de pasos de tiempo a calcular

# Resolución de la ecuación diferencial
# Llamamos al método de Euler para resolver la ecuación diferencial
t_valores, y_valores = metodo_euler(f, y0, t0, h, n_pasos)  

# Mostramos los valores
for t, y in zip(t_valores, y_valores): 
    print(f"t = {t:.2f}, y = {y:.4f}") 