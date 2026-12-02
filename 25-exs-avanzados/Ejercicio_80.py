## Ejercicio 80 ## 

import random

class EleccionPPC:
  # Definición de las opciones de juego
  PIEDRA = "piedra"
  PAPEL = "papel"
  TIJERAS = "tijeras"
  # Almacenamos las opciones de juego en una tupla
  OPCIONES = (PIEDRA, PAPEL, TIJERAS)

  def __init__(self, eleccion):
    # Verificamos si la elección del jugador es una de las opciones
    if eleccion.lower() not in EleccionPPC.OPCIONES:
      # Si no lo es, mostramos un error
      raise ValueError("Elección inválida. Elija entre: [piedra, papel, tijeras]")
    # Si es válida, inicializamos el atributo 'eleccion' con la elección del jugador
    self.eleccion = eleccion.lower()

  def __str__(self):
    """Método especial que devuelve la representación del objeto"""
    return self.eleccion

  def gana_a(self, otra_eleccion):
    """Método que devuelve True si la elección actual gana a 'otra_eleccion'"""
    # Almacenamos las combinaciones ganadoras en un diccionario
    combinaciones_ganadoras = {
      EleccionPPC.PIEDRA: EleccionPPC.TIJERAS,
      EleccionPPC.PAPEL: EleccionPPC.PIEDRA,
      EleccionPPC.TIJERAS: EleccionPPC.PAPEL,
    }
    return combinaciones_ganadoras[self.eleccion] == otra_eleccion.eleccion

class Jugador:
  def __init__(self, nombre):
    # Definición e inicialización del atributo 'nombre' del jugador
    self.nombre = nombre

  def mostrar_eleccion(self, eleccion):
    """Método que permite mostrar la elección del jugador"""
    print(f"El jugador {self.nombre} eligió: {eleccion}")

  def obtener_eleccion(self):
    """Método que permite obtener la elección del jugador"""
    eleccion = EleccionPPC(input("piedra, papel, o tijeras?: "))
    return eleccion

class Computadora:
  def __init__(self, nombre):
    # Definición e inicialización del atributo 'nombre' del ordenador
    self.nombre = nombre

  def obtener_eleccion(self):
    # Generamos aleatoriamente la elección del ordenador
    eleccion = random.choice(EleccionPPC.OPCIONES)
    return EleccionPPC(eleccion)

  def mostrar_eleccion(self, eleccion):
    # Mostramos la elección del ordenador
    print(f"El ordenador {self.nombre} eligió: {eleccion}")

class Juego:
  def __init__(self, jugador1, jugador2):
    # Definición de los atributos jugadores.
    # Inicialización de estos atributos con instancias de las clases Ordenador y Jugador
    self.jugador1 = jugador1
    self.jugador2 = jugador2

  def jugar_partida(self):
    """Método que permite a los jugadores jugar una partida"""
    # Obtener la elección de los jugadores
    eleccion1 = self.jugador1.obtener_eleccion()
    eleccion2 = self.jugador2.obtener_eleccion()
    # Mostrar la elección de los jugadores
    self.jugador1.mostrar_eleccion(eleccion1)
    self.jugador2.mostrar_eleccion(eleccion2)
    ## Determinamos el ganador de la partida
    # Si los dos jugadores hicieron la misma elección
    if str(eleccion1) == str(eleccion2):
      # Entonces es un empate
      print("Empate")
    else:
      # Si la elección del primer jugador gana a la del segundo jugador
      if eleccion1.gana_a(eleccion2):
        # Entonces el jugador 1 gana la partida
        print(f"El jugador {self.jugador1.nombre} ha ganado!")
      else:
        # De lo contrario, el jugador 2 gana la partida
        print(f"El jugador {self.jugador2.nombre} ha ganado!")

## Ejemplos de pruebas / Casos de uso
## Ejemplo de programa para iniciar el juego
jugar_partida = True  # variable que permite detener el juego
contador_partidas = 0  # variable que cuenta el número de partidas jugadas
# Pedimos al jugador que ingrese su nombre
nombre_jugador = input("¿Cuál es tu nombre?")
# Creamos una instancia de la clase Jugador
jugador = Jugador(nombre_jugador)
# Creamos una instancia de la clase Ordenador
computador = Computadora("Computador1")
# Creamos una instancia del juego
juego = Juego(jugador, computador)
print("\nIniciando el juego...")
while jugar_partida:
    print("-" * 10)
    # Incrementamos el contador en cada nueva partida
    contador_partidas += 1
    print(f"Partida N°{contador_partidas}")
    # Jugamos una nueva partida
    juego.jugar_partida()
    # Preguntamos al jugador si desea jugar otra partida
    nueva_partida = input("¿Quieres jugar otra partida? (Y/N)")
    # Si no quiere jugar otra partida
    if nueva_partida == "N":
        # detenemos el juego saliendo del bucle while
        jugar_partida = False

print("------- FIN ---------")