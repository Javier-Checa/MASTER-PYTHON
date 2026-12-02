## Ejercicio 94

# Importamos ThreadPoolExecutor para gestionar la ejecución 
# paralela de tareas
from concurrent.futures import ThreadPoolExecutor
# Aumentar el límite de dígitos para la conversión de enteros
import sys
# Puedes ajustar este número según tus necesidades
sys.set_int_max_str_digits(10000)  

def factorial_paralelo(n: int) -> int:
    # Definición de una función interna para calcular 
    # el factorial parcial
    def sub_factorial(inicio, fin):
        # Inicialización del resultado parcial en 1
        resultado = 1
        # Bucle para multiplicar todos los números desde inicio hasta fin inclusive
        for i in range(inicio, fin + 1):
            resultado *= i
        return resultado

    # Utilizamos ThreadPoolExecutor para gestionar el paralelismo
    with ThreadPoolExecutor() as ejecutor:
        # Envío de tareas para ejecutar sub_factorial en paralelo
        futures = [ejecutor.submit(sub_factorial, i, min(i + 10, n)) for i in range(1, n + 1, 10)]
        # Recuperación de los resultados de las tareas una vez finalizadas
        resultados = [f.result() for f in futures]
    # Inicialización del resultado final en 1
    resultado_final = 1
    # Bucle para combinar los resultados parciales en un resultado final
    for res in resultados:
        resultado_final *= res
    # Devolvemos el resultado final
    return resultado_final

# Pruebas de verificación
print(factorial_paralelo(15))
print(factorial_paralelo(30))