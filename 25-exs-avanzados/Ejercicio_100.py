## Ejercicio 100

import tkinter as tk 
import random  

# Parámetros del juego
TAMAÑO_CUADRÍCULA = 20  # Tamaño de la cuadrícula del juego (20x20 casillas)
TAMAÑO_CASILLA = 20  # Tamaño de cada casilla en píxeles
TAMAÑO_VENTANA = TAMAÑO_CUADRÍCULA * TAMAÑO_CASILLA  # Tamaño de la ventana en píxeles
COLOR_PACMAN = "yellow"  # Color de Pac-Man
COLOR_FANTASMA = "red"  # Color de los fantasmas
COLOR_MURO = "blue"  # Color de los muros
COLOR_PUNTO = "white"  # Color de los puntos

# Clase para gestionar el juego
class JuegoPacman:
    def __init__(self, ventana):
        self.ventana = ventana  # Ventana principal
        self.ventana.title("Pac-Man")  # Título de la ventana
        # Crear un canvas para dibujar el juego
        self.canvas = tk.Canvas(ventana, width=TAMAÑO_VENTANA, height=TAMAÑO_VENTANA, bg="black") 
        self.canvas.pack()  # Añadir el canvas a la ventana
        
        self.puntaje = 0  # Inicializar el puntaje
        self.direccion = "Stop"  # Dirección inicial de Pac-Man (sin movimiento)
        # Crear un botón para reiniciar el juego
        self.boton_reiniciar = tk.Button(ventana, text="Reiniciar", command=self.reiniciar_juego)
        self.boton_reiniciar.pack()  # Añadir el botón a la ventana

        self.crear_cuadrícula()  # Crear la cuadrícula del juego
        self.crear_pacman()  # Crear a Pac-Man
        self.crear_fantasmas()  # Crear los fantasmas
        self.crear_puntos()  # Crear los puntos
        self.crear_muros()  # Crear los muros
        self.actualizar_juego()  # Comenzar la actualización del juego
        
        self.ventana.bind("<KeyPress>", self.cambiar_direccion)  # Vincular las teclas del teclado para cambiar la dirección de Pac-Man

    # Creación de la cuadrícula del juego
    def crear_cuadrícula(self):
        self.cuadrícula = [[0 for _ in range(TAMAÑO_CUADRÍCULA)] for _ in range(TAMAÑO_CUADRÍCULA)]  # Inicializar una cuadrícula vacía

    # Creación de Pac-Man en el centro de la cuadrícula
    def crear_pacman(self):
        self.pos_pacman = [TAMAÑO_CUADRÍCULA // 2, TAMAÑO_CUADRÍCULA // 2]  # Posición inicial de Pac-Man (centro de la cuadrícula)
        x, y = self.get_coords_canvas(self.pos_pacman)  # Convertir la posición en coordenadas del canvas
        self.pacman = self.canvas.create_oval(x, y, x + TAMAÑO_CASILLA, y + TAMAÑO_CASILLA, fill=COLOR_PACMAN)  # Dibujar a Pac-Man en el canvas

    # Creación de los fantasmas en posiciones aleatorias
    def crear_fantasmas(self):
        self.fantasmas = []  # Lista para almacenar los fantasmas
        for _ in range(4):  # Crear 4 fantasmas
            # Posición aleatoria para cada fantasma
            pos_fantasma = [random.randint(0, TAMAÑO_CUADRÍCULA - 1), random.randint(0, TAMAÑO_CUADRÍCULA - 1)] 
            # Convertir la posición en coordenadas del canvas
            x, y = self.get_coords_canvas(pos_fantasma) 
            # Dibujar el fantasma en el canvas
            fantasma = self.canvas.create_rectangle(x, y, x + TAMAÑO_CASILLA, y + TAMAÑO_CASILLA, fill=COLOR_FANTASMA)
            self.fantasmas.append((fantasma, pos_fantasma))  # Añadir el fantasma a la lista

    # Creación de puntos en posiciones aleatorias
    def crear_puntos(self):
        self.puntos = []  # Lista para almacenar los puntos
        for _ in range(50):  # Crear 50 puntos
            # Posición aleatoria para cada punto
            pos_punto = [random.randint(0, TAMAÑO_CUADRÍCULA - 1), random.randint(0, TAMAÑO_CUADRÍCULA - 1)]  
            # Evitar colocar un punto en la posición de Pac-Man
            while pos_punto == self.pos_pacman: 
                # Generar una nueva posición
                pos_punto = [random.randint(0, TAMAÑO_CUADRÍCULA - 1), random.randint(0, TAMAÑO_CUADRÍCULA - 1)]  
            # Convertir la posición en coordenadas del canvas
            x, y = self.get_coords_canvas(pos_punto)
            # Dibujar el punto en el canvas
            punto = self.canvas.create_oval(x + 5, y + 5, x + 15, y + 15, fill = COLOR_PUNTO) 
            # Añadir el punto a la lista
            self.puntos.append((punto, pos_punto))  

    # Creación de muros en posiciones aleatorias
    def crear_muros(self):
        self.muros = []  # Lista para almacenar los muros
        for _ in range(20):  # Crear 20 muros
            pos_muro = [random.randint(0, TAMAÑO_CUADRÍCULA - 1), random.randint(0, TAMAÑO_CUADRÍCULA - 1)]  # Posición aleatoria para cada muro
            x, y = self.get_coords_canvas(pos_muro)  # Convertir la posición en coordenadas del canvas
            muro = self.canvas.create_rectangle(x, y, x + TAMAÑO_CASILLA, y + TAMAÑO_CASILLA, fill=COLOR_MURO)  # Dibujar el muro en el canvas
            self.muros.append((muro, pos_muro))  # Añadir el muro a la lista

    # Conversión de coordenadas de la cuadrícula en coordenadas del canvas
    def get_coords_canvas(self, pos_cuadrícula):
        x = pos_cuadrícula[0] * TAMAÑO_CASILLA  # Convertir el índice de columna en coordenadas x del canvas
        y = pos_cuadrícula[1] * TAMAÑO_CASILLA  # Convertir el índice de fila en coordenadas y del canvas
        return x, y  # Retornar las coordenadas

    # Verifica si una posición es un muro
    def es_muro(self, pos):
        return any(pos == pos_muro for _, pos_muro in self.muros)  # Retornar True si la posición es un muro, de lo contrario False

    # Cambio de dirección basado en la entrada del teclado
    def cambiar_direccion(self, event):
        if event.keysym in ["Up", "Down", "Left", "Right"]:  # Verificar si la tecla es una flecha direccional
            self.direccion = event.keysym  # Actualizar la dirección

    # Actualización del juego en cada intervalo de tiempo
    def actualizar_juego(self):
        self.mover_pacman()  # Mover a Pac-Man
        self.mover_fantasmas()  # Mover a los fantasmas
        self.verificar_colisiones()  # Verificar las colisiones
        self.ventana.after(200, self.actualizar_juego)  # Reprogramar la actualización del juego después de 200 ms

    # Movimiento de Pac-Man según la dirección actual
    def mover_pacman(self):
        nueva_pos = self.pos_pacman[:]  # Copiar la posición actual de Pac-Man
        if self.direccion == "Up":  # Si la dirección es hacia arriba
            nueva_pos[1] -= 1  # Decrementar la posición en y
        elif self.direccion == "Down":  # Si la dirección es hacia abajo
            nueva_pos[1] += 1  # Incrementar la posición en y
        elif self.direccion == "Left":  # Si la dirección es hacia la izquierda
            nueva_pos[0] -= 1  # Decrementar la posición en x
        elif self.direccion == "Right":  # Si la dirección es hacia la derecha
            nueva_pos[0] += 1  # Incrementar la posición en x

        # Limitación del movimiento de Pac-Man a los bordes de la ventana y verificación de los muros
        if (0 <= nueva_pos[0] < TAMAÑO_CUADRÍCULA and
            0 <= nueva_pos[1] < TAMAÑO_CUADRÍCULA and
            not self.es_muro(nueva_pos)):  # Si la nueva posición es válida y no es un muro
            self.pos_pacman = nueva_pos  # Actualizar la posición de Pac-Man

        x, y = self.get_coords_canvas(self.pos_pacman)  # Convertir la posición en coordenadas del canvas
        self.canvas.coords(self.pacman, x, y, x + TAMAÑO_CASILLA, y + TAMAÑO_CASILLA)  # Actualizar la posición de Pac-Man en el canvas

    # Movimiento de los fantasmas a posiciones aleatorias
    def mover_fantasmas(self):
        for fantasma, pos_fantasma in self.fantasmas:  # Para cada fantasma
            direccion = random.choice(["Up", "Down", "Left", "Right"])  # Elegir una dirección aleatoria
            nueva_pos = pos_fantasma[:]  # Copiar la posición actual del fantasma
            if direccion == "Up":  # Si la dirección es hacia arriba
                nueva_pos[1] -= 1  # Decrementar la posición en y
            elif direccion == "Down":  # Si la dirección es hacia abajo
                nueva_pos[1] += 1  # Incrementar la posición en y
            elif direccion == "Left":  # Si la dirección es hacia la izquierda
                nueva_pos[0] -= 1  # Decrementar la posición en x
            elif direccion == "Right":  # Si la dirección es hacia la derecha
                nueva_pos[0] += 1  # Incrementar la posición en x

            # Limitación del movimiento de los fantasmas a los bordes de la ventana y verificación de los muros
            if (0 <= nueva_pos[0] < TAMAÑO_CUADRÍCULA and
                0 <= nueva_pos[1] < TAMAÑO_CUADRÍCULA and
                not self.es_muro(nueva_pos)):  # Si la nueva posición es válida y no es un muro
                pos_fantasma[:] = nueva_pos  # Actualizar la posición del fantasma

            x, y = self.get_coords_canvas(pos_fantasma)  # Convertir la posición en coordenadas del canvas
            self.canvas.coords(fantasma, x, y, x + TAMAÑO_CASILLA, y + TAMAÑO_CASILLA)  # Actualizar la posición del fantasma en el canvas

    # Verificación de colisiones entre Pac-Man, los fantasmas y los puntos
    def verificar_colisiones(self):
        for punto, pos_punto in self.puntos:  # Para cada punto
            if self.pos_pacman == pos_punto:  # Si Pac-Man está en la misma posición que un punto
                self.canvas.delete(punto)  # Eliminar el punto del canvas
                self.puntos.remove((punto, pos_punto))  # Retirar el punto de la lista
                self.puntaje += 10  # Incrementar el puntaje en 10 puntos
                self.actualizar_puntaje()  # Actualizar la visualización del puntaje

        for _, pos_fantasma in self.fantasmas:  # Para cada fantasma
            if self.pos_pacman == pos_fantasma:  # Si Pac-Man está en la misma posición que un fantasma
                self.fin_juego()  # Terminar el juego

    # Actualización de la visualización del puntaje
    def actualizar_puntaje(self):
        self.canvas.delete("puntaje")  # Eliminar la visualización anterior del puntaje
        # Mostrar el nuevo puntaje
        self.canvas.create_text(TAMAÑO_VENTANA - 50, 10, text=f"Puntaje: {self.puntaje}", fill="white", tag="puntaje") 

    # Mostrar el mensaje de fin de juego y detener el juego
    def fin_juego(self):
        self.direccion = "Stop"  # Detener a Pac-Man
        # Mostrar el mensaje de fin de juego
        self.canvas.create_text(TAMAÑO_VENTANA // 2, TAMAÑO_VENTANA // 2, text="Fin del juego", fill="red", font=("Arial", 24))  
        self.ventana.unbind("<KeyPress>")  # Desactivar los controles del teclado
        self.detener_fantasmas()  # Detener el movimiento de los fantasmas

    # Detener el movimiento de los fantasmas
    def detener_fantasmas(self):
        for _, pos_fantasma in self.fantasmas:  # Para cada fantasma
            pos_fantasma[:] = [-1, -1]  # Mover los fantasmas fuera de la cuadrícula

    # Reiniciar el juego
    def reiniciar_juego(self):
        self.canvas.delete("all")  # Eliminar todos los elementos del canvas
        self.puntaje = 0  # Reiniciar el puntaje
        self.direccion = "Stop"  # Detener a Pac-Man
        self.crear_cuadrícula()  # Recrear la cuadrícula
        self.crear_pacman()  # Recrear a Pac-Man
        self.crear_fantasmas()  # Recrear los fantasmas
        self.crear_puntos()  # Recrear los puntos
        self.crear_muros()  # Recrear los muros
        self.actualizar_puntaje()  # Actualizar la visualización del puntaje
        self.ventana.bind("<KeyPress>", self.cambiar_direccion)  # Reactivar los controles del teclado

# Creación de la ventana principal
app = tk.Tk()  # Crear una nueva ventana Tkinter
juego = JuegoPacman(app)  # Crear una instancia del juego Pac-Man
app.mainloop()  # Iniciar el bucle principal de Tkinter