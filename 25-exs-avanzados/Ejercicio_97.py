## Ejercicio 97

import tkinter as tk
from tkinter import filedialog, messagebox, colorchooser, font

def abrir_archivo():
    """Esta función permite abrir un archivo de texto desde la ventana de la aplicación"""
    global ruta_archivo
    ruta_archivo = filedialog.askopenfilename(filetypes=[("Archivo de texto", "*.txt")])
    if ruta_archivo:
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            area_texto.delete(1.0, tk.END)
            area_texto.insert(tk.END, archivo.read())
        area_texto.edit_modified(False)

def guardar_archivo_como():
    """Esta función permite guardar el contenido en un archivo de texto con un nuevo nombre"""
    global ruta_archivo
    ruta_archivo = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Archivo de texto", "*.txt")])
    if ruta_archivo:
        with open(ruta_archivo, 'w', encoding='utf-8') as archivo:
            archivo.write(area_texto.get(1.0, tk.END))
        area_texto.edit_modified(False)

def cambiar_tamanio_fuente():
    """Esta función permite cambiar el tamaño de la fuente"""
    tamanio = tamanio_fuente_var.get()
    fuente_area_texto.configure(size=tamanio)

def cambiar_color_texto():
    """Esta función permite cambiar el color de la fuente"""
    color = colorchooser.askcolor()[1]
    if color:
        area_texto.config(fg=color)

def cerrar_aplicacion():
    """Esta función permite cerrar la aplicación haciendo clic en el botón 'Salir' """
    if area_texto.edit_modified():
        respuesta = messagebox.askyesnocancel("Salir", "¿Desea guardar los cambios antes de salir?")
        if respuesta:
            guardar_archivo_como()
            app.destroy()
        elif respuesta is None:
            return
    app.destroy()

# Crear la ventana principal de la aplicación
app = tk.Tk()
app.title("Editor de texto")

ruta_archivo = None

# Crear un widget de texto para el área principal del editor
fuente_area_texto = font.Font(family="Arial", size=12)
area_texto = tk.Text(app, wrap='word', font=fuente_area_texto)
area_texto.pack(expand=1, fill='both')

area_texto.edit_modified(False)

# Crear una barra de menú
barra_menu = tk.Menu(app)
app.config(menu=barra_menu)

# Crear un menú "Archivo"
archivo_menu = tk.Menu(barra_menu, tearoff=0)
barra_menu.add_cascade(label="Archivo", menu=archivo_menu)
archivo_menu.add_command(label="Abrir", command=abrir_archivo)
archivo_menu.add_command(label="Guardar como", command=guardar_archivo_como)
archivo_menu.add_separator()
archivo_menu.add_command(label="Salir", command=cerrar_aplicacion)

# Crear un menú "Formato"
formato_menu = tk.Menu(barra_menu, tearoff=0)
barra_menu.add_cascade(label="Formato", menu=formato_menu)

# Crear un submenú para el tamaño de la fuente
tamanio_fuente_var = tk.IntVar(value=12)
tamanio_fuente_menu = tk.Menu(formato_menu, tearoff=0)
formato_menu.add_cascade(label="Tamaño de Fuente", menu=tamanio_fuente_menu)
for tamanio in range(8, 30, 2):
    tamanio_fuente_menu.add_radiobutton(label=str(tamanio), variable=tamanio_fuente_var, command=cambiar_tamanio_fuente)

# Añadir una opción para cambiar el color del texto
formato_menu.add_command(label="Color de Texto", command=cambiar_color_texto)

# Ejecutar el bucle principal
app.mainloop()