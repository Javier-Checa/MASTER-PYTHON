## Ejercicio 76 ## 

import random
import time

class NivelDificultad: 
    def __init__(self, nivel):
        # Inicialización de los atributos
        self.nivel = nivel  # nivel de dificultad
        # Inicialización de los intervalos y el número de intentos según el nivel de dificultad
        if nivel == "facil":
            self.valor_min = 5
            self.valor_max = 10
            self.num_intentos = 3
        elif nivel == "medio":
            self.valor_min = 5
            self.valor_max = 20
            self.num_intentos = 6
        elif nivel == "dificil":
            self.valor_min = 5 
            self.valor_max = 40
            self.num_intentos = 8
            
class JuegoAdivinanza: 
    def __init__(self):
        self.nivel_actual = None
        self.numero_adivinanza = None

    def generar_numero_adivinanza(self):
        # Si el nivel de dificultad ha sido definido
        if self.nivel_actual:
            # Entonces generamos el número a adivinar
            self.numero_adivinanza = random.randint(self.nivel_actual.valor_min, self.nivel_actual.valor_max)
        # De lo contrario
        else:
            # Mostramos un mensaje indicando que debe elegir un nivel de dificultad primero
            raise ValueError("No ha seleccionado el nivel de dificultad. Por favor, seleccione un nivel primero.")

    def jugar(self, nombre_jugador, nivel_dificultad):
        # Inicializamos el nivel actual con una instancia de la clase NivelDificultad
        self.nivel_actual = NivelDificultad(nivel_dificultad)
        # Generar el número a adivinar
        self.generar_numero_adivinanza()
        # Información sobre el desarrollo del juego
        print(f"Estás jugando como {nombre_jugador}.\nNúmero de intentos: {self.nivel_actual.num_intentos}\nEl número a adivinar está en el intervalo [{self.nivel_actual.valor_min},{self.nivel_actual.valor_max}]")      
        time.sleep(1)  # pausa de 1 segundo antes de comenzar el juego (opcional)
        print("-" * 20)
        print("Comenzando el juego:")
        # Iteramos según el número de intentos que el jugador tiene durante el juego
        for intento in range(1, self.nivel_actual.num_intentos + 1):
            # Bloque de manejo de errores
            try:
                # Pedimos al usuario que elija un número
                num_adivinado = int(input(f"Elige un número #{intento}: "))
            except ValueError:
                # Si el número no es un entero, mostramos un mensaje
                print("El número ingresado no es válido. Por favor, elija un número entero.")
                continue
            # Verificamos si el número está dentro del intervalo
            if num_adivinado < self.nivel_actual.valor_min or num_adivinado > self.nivel_actual.valor_max:
                # Si no lo está, mostramos un mensaje
                print(f"El número ingresado está fuera del intervalo [{self.nivel_actual.valor_min},{self.nivel_actual.valor_max}]")
                continue
            # Si el número coincide con el número a adivinar
            if num_adivinado == self.numero_adivinanza:
                # Entonces el jugador ha encontrado el número
                print(f"¡Felicidades! Encontraste el número en {intento} intentos.")
                return
            # Orientación para el jugador
            # Si el número ingresado es menor que el número a adivinar
            elif num_adivinado < self.numero_adivinanza:
                print("El número elegido es bajo, intenta uno más alto.")
            # De lo contrario
            else:
                print("El número elegido es alto, intenta uno más bajo.")

        # Si el jugador ha superado el número de intentos permitido
        print(f"Has superado el número de intentos permitidos. El número era {self.numero_adivinanza}.")

## Ejemplos de pruebas / Casos de uso
## Creación de las instancias de la clase JuegoAdivinanza
# Nivel fácil
juego_adivinanza_1 = JuegoAdivinanza()
juego_adivinanza_1.jugar("julien@147", "facil")

# # Nivel medio
# juego_adivinanza_2 = JuegoAdivinanza()
# juego_adivinanza_2.jugar("julien@147", "medio")

# # Nivel difícil
# juego_adivinanza_3 = JuegoAdivinanza()
# juego_adivinanza_3.jugar("julien@147", "dificil")