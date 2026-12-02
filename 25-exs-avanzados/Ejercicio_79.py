## Ejercicio 79 ## 

import tkinter as tk

class GestorTareas:
    def __init__(self, usuario):
        self.usuario = usuario
        usuario.title("Gestor de tareas")
        self.tareas = []
        self.var_tareas = tk.StringVar(value=self.tareas)
        self.etiqueta = tk.Label(usuario, text="Introduzca la tarea:")
        self.entrada = tk.Entry(usuario)
        self.boton_agregar = tk.Button(usuario, text="Agregar tarea", command=self.agregar_tarea)
        self.lista_tareas = tk.Listbox(usuario, listvariable=self.var_tareas)
        self.boton_eliminar = tk.Button(usuario, text="Eliminar tarea", command=self.eliminar_tarea)
        
        self.etiqueta.grid(row=0, column=0)
        self.entrada.grid(row=0, column=1)
        self.boton_agregar.grid(row=0, column=2)
        self.lista_tareas.grid(row=1, column=1)
        self.boton_eliminar.grid(row=2, column=1)

    def agregar_tarea(self):
        tarea = self.entrada.get().strip()
        if tarea:
            self.tareas.append(tarea)
            self.var_tareas.set(self.tareas)
            self.entrada.delete(0, "end")
    
    def eliminar_tarea(self):
        tarea_seleccionada = self.lista_tareas.curselection()
        if tarea_seleccionada:
            del self.tareas[tarea_seleccionada[0]]
            self.var_tareas.set(self.tareas)

test = tk.Tk()
test.geometry("300x300")
app = GestorTareas(test)
test.mainloop()