## Ejercicio 23 ## 

def miFuncionRange(idx_inicio, idx_final=None, paso=1):
    # si el índice final no está especificado
    if idx_final is None:
        ## entonces el índice final se convierte en el índice inicial
        idx_final = idx_inicio
        ## luego el índice inicial es 0
        idx_inicio = 0

    # manejo de errores con respecto al paso
    # verificar si el paso es igual a 0
    if paso == 0:
        # si es el caso, lanzar un error
        raise ValueError("El parámetro paso de la función miFuncionRange() debe ser diferente de 0")

    if paso > 0:
        idx_actual = idx_inicio
        while idx_actual < idx_final:
            yield idx_actual
            idx_actual += paso
    else:
        idx_actual = idx_inicio
        while idx_actual > idx_final:
            yield idx_actual
            idx_actual += paso

# Pruebas de verificación
# Iterar sobre miFuncionRange()
for i in miFuncionRange(4):
    print(i, end = " ") ## resultado : 0 1 2 3
print("\n")
for i in miFuncionRange(0,4,2):
    print(i, end = " ") ## resultado : 0 2
print("\n")
for i in miFuncionRange(10,0,-3):
    print(i, end = " ") ## resultado : 10 7 4 1