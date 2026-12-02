## Ejercicio 36 ## 
### Primer Programa ###

## inicialización de la lista L
L = [4, 8, 12]

## 3 métodos para copiar la lista L
L1 = L[:] ## 1º
L2 = L.copy() ## 2º
L3 = list(L) ## 3º

## mostrar los valores antes de modificar L
print("Antes de modificar L: ")
print("L =", L)
print("L1 =", L1)
print("L2 =", L2)
print("L3 =", L3)
print("\n")
## modificamos el segundo elemento de L
L[1] = 'a'

## mostrar los valores después de modificar L
print("Después de modificar L: ")
print("L =", L)
print("L1 =", L1)
print("L2 =", L2)
print("L3 =", L3)

print("\n")
## Mostrar las ubicaciones de memoria con la función id()
print("id(L) =", id(L))
print("id(L1) =", id(L1))
print("id(L2) =", id(L2))
print("id(L3) =", id(L3))

#########################################################################
## Ejercicio 36 ## 
### Segundo Programa ###
#########################################################################
L = [4,8,12]

L4 = L

L += [8,9]
print("Usando el operador += : ")
print("L =",L)
print("L4 =", L4)
print("id(L) =", id(L))
print("id(L4) =", id(L4))
print("\n")
L = [4,8,12]
L4 = L
L = L + [8,9]
print("Usando el operador + : ")
print("L =",L)
print("L4 =",L4)
print("id(L) =", id(L))
print("id(L4) =", id(L4))