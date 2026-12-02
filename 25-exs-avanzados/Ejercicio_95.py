## Ejercicio 95

# Importamos ThreadPoolExecutor para gestionar la ejecución 
# paralela de tareas
from concurrent.futures import ThreadPoolExecutor

def suma_matriz_paralela(M):
    """Función para calcular la suma de los elementos de una matriz en paralelo"""
    
    def suma_fila(fila):
        """Función interna para calcular la suma de los elementos de una fila """
        return sum(fila)
    # Utilizamos ThreadPoolExecutor para gestionar el paralelismo
    with ThreadPoolExecutor() as ejecutor:
        # Envío de tareas para ejecutar suma_fila en paralelo para 
        # cada fila de la matriz
        futures = [ejecutor.submit(suma_fila, fila) for fila in matriz]
        # Recuperación de los resultados de las tareas una vez finalizadas
        resultados = [f.result() for f in futures]
    # Devolvemos la suma total de los resultados de las sumas de cada fila
    return sum(resultados)

# Pruebas de verificación
matriz = [
    [5, 8, 3],
    [4, 3, 6],
    [7, 2, -1]
]
print(suma_matriz_paralela(matriz)) 