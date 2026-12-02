## Ejercicio 38 ## 

def comparar_listas(L1, L2):
    return {
        'igualdad_estructural': L1 == L2,
        'igualdad_física': L1 is L2
           }

# Pruebas de verificación
L1 = [1,2,3]
L2 = [1,2,3]
L3 = L1

print("Comparación entre L1 y L2 :", comparar_listas(L1,L2))
print("Comparación entre L1 y L3 :", comparar_listas(L1,L3))