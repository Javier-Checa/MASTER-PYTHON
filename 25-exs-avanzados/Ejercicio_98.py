## Ejercicio 98

import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

class AppVisorImagen:
    def __init__(self, app):
        self.app = app
        self.app.title("Aplicación de Visualización de Imágenes")
        self.indice_imagen = 0
        self.lista_imagenes = []

        # Configuración de la interfaz gráfica
        self.canvas = tk.Canvas(app, width=800, height=600)
        self.canvas.pack()

        self.etiqueta_imagen = tk.Label(app, text="", font=("Helvetica", 12))
        self.etiqueta_imagen.pack(pady=10)

        self.marco_botones = tk.Frame(app)
        self.marco_botones.pack(pady=20)

        # Botón "Anterior" para mostrar la imagen anterior
        self.boton_anterior = tk.Button(self.marco_botones, text="Anterior", command=self.mostrar_imagen_anterior)
        self.boton_anterior.pack(side=tk.LEFT, padx=10)

        # Botón "Siguiente" para mostrar la imagen siguiente
        self.boton_siguiente = tk.Button(self.marco_botones, text="Siguiente", command=self.mostrar_imagen_siguiente)
        self.boton_siguiente.pack(side=tk.RIGHT, padx=10)

        # Botón "Cargar imágenes" para cargar las imágenes desde un directorio
        self.boton_cargar = tk.Button(app, text="Cargar imágenes", command=self.cargar_imagenes)
        self.boton_cargar.pack(pady=10)

    def cargar_imagenes(self):
        # Abrir un cuadro de diálogo para seleccionar el directorio que contiene las imágenes
        carpeta_seleccionada = filedialog.askdirectory()
        if not carpeta_seleccionada:
            messagebox.showerror("Error", "No se ha seleccionado ningún directorio.")
            return

        # Cargar las rutas de los archivos de imagen con extensiones válidas
        extensiones_validas = ('.png', '.jpg', '.jpeg', '.gif', '.bmp')
        self.lista_imagenes = [os.path.join(carpeta_seleccionada, f) for f in os.listdir(carpeta_seleccionada) if f.lower().endswith(extensiones_validas)]
        self.lista_imagenes.sort()

        if not self.lista_imagenes:
            self.etiqueta_imagen.config(text="No se encontraron imágenes en el directorio seleccionado.")
        else:
            self.indice_imagen = 0  # Restablecer el índice a la primera imagen
            self.mostrar_imagen()

    def mostrar_imagen(self):
        if not self.lista_imagenes:
            return

        # Obtener la ruta de la imagen actual
        ruta_imagen = self.lista_imagenes[self.indice_imagen]
        # Abrir y redimensionar la imagen
        imagen = Image.open(ruta_imagen)
        imagen = imagen.resize((800, 600), Image.LANCZOS)
        self.tk_imagen = ImageTk.PhotoImage(imagen)
        # Mostrar la imagen en el canvas
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.tk_imagen)

        # Mostrar el nombre de la imagen
        nombre_imagen = os.path.basename(ruta_imagen)
        self.etiqueta_imagen.config(text=nombre_imagen)

    def mostrar_imagen_anterior(self):
        if self.lista_imagenes:
            self.indice_imagen = (self.indice_imagen - 1) % len(self.lista_imagenes)
            self.mostrar_imagen()

    def mostrar_imagen_siguiente(self):
        if self.lista_imagenes:
            self.indice_imagen = (self.indice_imagen + 1) % len(self.lista_imagenes)
            self.mostrar_imagen()

if __name__ == "__main__":
    root = tk.Tk()
    app = AppVisorImagen(root)
    root.mainloop()