## Ejercicio 96

import tkinter as tk
from tkinter import messagebox

def suma():
    """Función que permite realizar la operación 'suma'"""
    try:
        # los números ingresados por el usuario
        num_1 = float(entrada1.get())
        num_2 = float(entrada2.get())
        # cálculo de la suma
        resultado = num_1 + num_2
        # actualización del resultado mostrado en la ventana GUI
        etiqueta_resultado.config(text=f"Resultado: {resultado}")
    except ValueError:
        messagebox.showerror("Entrada no válida", "Por favor ingrese números válidos")

# Función para realizar la resta
def resta():
    """Función que permite realizar la operación 'resta'"""
    try:
        num_1 = float(entrada1.get())
        num_2 = float(entrada2.get())
        resultado = num_1 - num_2
        etiqueta_resultado.config(text=f"Resultado: {resultado}")
    except ValueError:
        messagebox.showerror("Entrada no válida", "Por favor ingrese números válidos")

# Función para realizar la multiplicación
def multiplicacion():
    """Función que permite realizar la multiplicación"""
    try:
        num_1 = float(entrada1.get())
        num_2 = float(entrada2.get())
        resultado = num_1 * num_2
        etiqueta_resultado.config(text=f"Resultado: {resultado}")
    except ValueError:
        messagebox.showerror("Entrada no válida", "Por favor ingrese números válidos")

# Función para realizar la división
def division():
    """Función que permite realizar la división"""
    try:
        num_1 = float(entrada1.get())
        num_2 = float(entrada2.get())
        if num_2 == 0:
            messagebox.showerror("Error matemático", "La división por 0 no está permitida")
        else:
            resultado = num_1 / num_2
            etiqueta_resultado.config(text=f"Resultado: {resultado}")
    except ValueError:
        messagebox.showerror("Entrada no válida", "Por favor ingrese números válidos")

# Configuración de la ventana de la aplicación
app = tk.Tk()
app.title("Calculadora Básica")

# Crear y colocar los widgets de entrada para los números
entrada1 = tk.Entry(app)
entrada1.grid(row=0, column=0, padx=10, pady=10)

entrada2 = tk.Entry(app)
entrada2.grid(row=0, column=1, padx=10, pady=10)

# Crear y colocar los botones para las diferentes operaciones
boton_sumar = tk.Button(app, text="Sumar", command=suma)
boton_sumar.grid(row=1, column=0, padx=10, pady=10)

boton_restar = tk.Button(app, text="Restar", command=resta)
boton_restar.grid(row=1, column=1, padx=10, pady=10)

boton_multiplicar = tk.Button(app, text="Multiplicar", command=multiplicacion)
boton_multiplicar.grid(row=2, column=0, padx=10, pady=10)

boton_dividir = tk.Button(app, text="Dividir", command=division)
boton_dividir.grid(row=2, column=1, padx=10, pady=10)

# Crear y colocar la etiqueta para mostrar el resultado
etiqueta_resultado = tk.Label(app, text="Resultado: ")
etiqueta_resultado.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

# Ejecutar el bucle principal
app.mainloop()