## Ejercicio 25 ## 

def F(n):
    # caso base
    if n == 0:
        return 1
    else:
        # fórmula F(n)
        return n - M(F(n - 1))

def M(n):
    # caso base
    if n == 0:
        return 0
    else:
        # fórmula M(n)
        return n - F(M(n - 1))

# Pruebas de verificación
print(F(0))
print(M(0)) 
print(F(7))  
print(M(7)) 