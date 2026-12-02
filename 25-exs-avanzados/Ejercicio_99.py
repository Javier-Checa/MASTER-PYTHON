## Ejercicio 99

import tkinter as tk  
from tkinter import messagebox  

# Definición de la clase TicTacToe 
class TicTacToe:
    def __init__(self, app):
        self.app = app
        self.app.title("Tic-Tac-Toe")  # Definición del título de la ventana
        self.jugador = "X"  # Inicialización del jugador actual a "X"
        # Creación de una cuadrícula de botones 3x3
        self.botones = [[None for _ in range(3)] for _ in range(3)]
        self.crear_botones()  # Llamada al método para crear los botones del juego
        # Creación de un botón para reiniciar el juego
        self.boton_reiniciar = tk.Button(self.app, text="Reiniciar", command=self.reiniciar_juego)
        self.boton_reiniciar.pack(pady=10)  # Agregar el botón a la interfaz con un espacio vertical

    def crear_botones(self):
        marco = tk.Frame(self.app)  # Creación de un marco para contener los botones
        marco.pack()  # Agregar el marco a la interfaz
        for i in range(3):
            for j in range(3):
                # Creación de cada botón con propiedades de texto, fuente, tamaño y un comando
                boton = tk.Button(marco, text="", font=("Helvetica", 20), width=5, height=2,
                                   command=lambda i=i, j=j: self.al_hacer_clic_boton(i, j))
                boton.grid(row=i, column=j)  # Colocación del botón en la cuadrícula
                self.botones[i][j] = boton  # Almacenamiento del botón en la cuadrícula de botones

    def al_hacer_clic_boton(self, i, j):
        # Si el botón está vacío y no hay un ganador aún
        if self.botones[i][j]["text"] == "" and not self.verificar_ganador():
            self.botones[i][j]["text"] = self.jugador  # Actualizar el texto del botón con el jugador actual
            if self.verificar_ganador():  # Verificar si el jugador actual ha ganado
                messagebox.showinfo("¡Felicidades!", f"El jugador '{self.jugador}' ha ganado!")  # Mostrar un mensaje de victoria
            elif self.es_empate():  # Verificar si el juego es un empate
                messagebox.showinfo("Empate", "¡Es un empate!")  # Mostrar un mensaje de empate
            # Cambiar de jugador: "X" se convierte en "O" y viceversa
            self.jugador = "O" if self.jugador == "X" else "X"

    def verificar_ganador(self):
        for i in range(3):
            # Verificar las filas para una condición de victoria
            if self.botones[i][0]["text"] == self.botones[i][1]["text"] == self.botones[i][2]["text"] != "":
                return True
            # Verificar las columnas para una condición de victoria
            if self.botones[0][i]["text"] == self.botones[1][i]["text"] == self.botones[2][i]["text"] != "":
                return True
        # Verificar las diagonales para una condición de victoria
        if self.botones[0][0]["text"] == self.botones[1][1]["text"] == self.botones[2][2]["text"] != "":
            return True
        if self.botones[0][2]["text"] == self.botones[1][1]["text"] == self.botones[2][0]["text"] != "":
            return True
        return False  # Retorna False si ninguna condición de victoria está cumplida

    def es_empate(self):
        # Verificar si todos los botones están llenos sin que haya un ganador
        for linea in self.botones:
            for boton in linea:
                if boton["text"] == "":
                    return False  # Retorna False si al menos un botón está vacío
        return True  # Retorna True si todos los botones están llenos

    def reiniciar_juego(self):
        self.jugador = "X"  # Reiniciar el jugador actual a "X"
        for linea in self.botones:
            for boton in linea:
                boton["text"] = ""  # Borrar el texto de todos los botones para reiniciar el juego

# Ejecución del programa principal
if __name__ == "__main__":
    app = tk.Tk()  # Creación de la aplicación Tkinter
    juego = TicTacToe(app)  # Creación de una instancia del juego TicTacToe
    app.mainloop()  # Lanzamiento del bucle principal de la aplicación