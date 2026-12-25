"""Calculadora científica con Tkinter. Ejecutar: python calculadora_cientifica.py"""
import ast
import math
import operator
import tkinter as tk

OPERADORES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def potencia(base, exponente):
    # math.pow trabaja con float: evita números gigantes que congelen la ventana
    return math.pow(base, exponente)


def factorial(n):
    if n != int(n) or n < 0 or n > 170:
        raise ValueError("factorial: entero entre 0 y 170")
    return math.factorial(int(n))


def limpiar(x):
    """Elimina residuos como sin(180°) = 1.22e-16."""
    return 0.0 if abs(x) < 1e-12 else x


def evaluar(expresion, grados=True, ans=0.0):
    """Evalúa una expresión matemática sin usar eval()."""
    def a_rad(x):
        return math.radians(x) if grados else x

    def de_rad(x):
        return math.degrees(x) if grados else x

    def tangente(x):
        r = a_rad(x)
        if abs(math.cos(r)) < 1e-12:
            raise ValueError("tangente no definida")
        return limpiar(math.tan(r))

    funciones = {
        "sin": lambda x: limpiar(math.sin(a_rad(x))),
        "cos": lambda x: limpiar(math.cos(a_rad(x))),
        "tan": tangente,
        "asin": lambda x: de_rad(math.asin(x)),
        "acos": lambda x: de_rad(math.acos(x)),
        "atan": lambda x: de_rad(math.atan(x)),
        "ln": math.log,
        "log": math.log10,
        "sqrt": math.sqrt,
        "abs": abs,
        "exp": math.exp,
        "fact": factorial,
    }
    constantes = {"pi": math.pi, "e": math.e, "Ans": ans}

    def nodo(n):
        if isinstance(n, ast.Constant) and type(n.value) in (int, float):
            return float(n.value)
        if isinstance(n, ast.Name) and n.id in constantes:
            return constantes[n.id]
        if isinstance(n, ast.BinOp):
            izq, der = nodo(n.left), nodo(n.right)
            if isinstance(n.op, ast.Pow):
                return potencia(izq, der)
            if type(n.op) in OPERADORES:
                return OPERADORES[type(n.op)](izq, der)
        if isinstance(n, ast.UnaryOp) and type(n.op) in OPERADORES:
            return OPERADORES[type(n.op)](nodo(n.operand))
        if (isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                and n.func.id in funciones and len(n.args) == 1 and not n.keywords):
            return funciones[n.func.id](nodo(n.args[0]))
        raise SyntaxError("expresión no válida")

    texto = (expresion.replace("×", "*").replace("÷", "/")
             .replace("−", "-").replace("^", "**").replace("π", "pi")
             .replace("√", "sqrt").replace(",", "."))
    # Cierra los paréntesis que falten al final
    texto += ")" * max(0, texto.count("(") - texto.count(")"))
    resultado = nodo(ast.parse(texto.strip(), mode="eval").body)
    if not math.isfinite(resultado):
        raise OverflowError
    return resultado


def formatear(x):
    if x == 0:
        return "0"
    return f"{x:.12g}"


class Calculadora(tk.Tk):
    FONDO, PANTALLA = "#1e1f26", "#2a2c36"
    COLORES = {"num": "#3b3e4d", "op": "#4a5a8a", "fn": "#2f3240",
               "borrar": "#9a4650", "igual": "#2e8b6d"}

    # (texto del botón, texto que inserta o acción, color)
    BOTONES = [
        [("DEG", "modo", "fn"), ("MC", "mc", "fn"), ("MR", "mr", "fn"), ("M+", "m+", "fn"), ("M−", "m-", "fn")],
        [("sin", "sin(", "fn"), ("cos", "cos(", "fn"), ("tan", "tan(", "fn"), ("ln", "ln(", "fn"), ("log", "log(", "fn")],
        [("sin⁻¹", "asin(", "fn"), ("cos⁻¹", "acos(", "fn"), ("tan⁻¹", "atan(", "fn"), ("eˣ", "exp(", "fn"), ("10ˣ", "10^(", "fn")],
        [("x²", "^2", "fn"), ("xʸ", "^", "fn"), ("√", "√(", "fn"), ("n!", "fact(", "fn"), ("|x|", "abs(", "fn")],
        [("(", "(", "op"), (")", ")", "op"), ("mod", "%", "op"), ("C", "c", "borrar"), ("⌫", "del", "borrar")],
        [("7", "7", "num"), ("8", "8", "num"), ("9", "9", "num"), ("÷", "÷", "op"), ("π", "π", "fn")],
        [("4", "4", "num"), ("5", "5", "num"), ("6", "6", "num"), ("×", "×", "op"), ("e", "e", "fn")],
        [("1", "1", "num"), ("2", "2", "num"), ("3", "3", "num"), ("−", "−", "op"), ("1/x", "1/(", "fn")],
        [("0", "0", "num"), (".", ".", "num"), ("Ans", "Ans", "num"), ("+", "+", "op"), ("=", "=", "igual")],
    ]

    def __init__(self):
        super().__init__()
        self.title("Calculadora científica")
        self.configure(bg=self.FONDO, padx=8, pady=8)
        self.minsize(380, 560)

        self.grados = True
        self.ans = 0.0
        self.memoria = 0.0
        self.recien_calculado = False

        self.historial = tk.StringVar()
        tk.Label(self, textvariable=self.historial, anchor="e", bg=self.FONDO,
                 fg="#8d91a5", font=("Segoe UI", 11)).grid(
            row=0, column=0, columnspan=5, sticky="ew")

        self.pantalla = tk.Entry(self, justify="right", font=("Consolas", 24),
                                 bg=self.PANTALLA, fg="white", relief="flat",
                                 insertbackground="white", width=18)
        self.pantalla.grid(row=1, column=0, columnspan=5, sticky="ew", ipady=10)

        self.estado = tk.StringVar()
        tk.Label(self, textvariable=self.estado, anchor="w", bg=self.FONDO,
                 fg="#e0a458", font=("Segoe UI", 10)).grid(
            row=2, column=0, columnspan=5, sticky="ew", pady=(2, 4))

        for f, fila in enumerate(self.BOTONES, start=3):
            self.rowconfigure(f, weight=1)
            for c, (texto, accion, tipo) in enumerate(fila):
                # Label en vez de Button: así los colores también se ven en macOS
                boton = tk.Label(self, text=texto, bg=self.COLORES[tipo], fg="white",
                                 font=("Segoe UI", 13), cursor="hand2",
                                 width=5, pady=8)
                boton.grid(row=f, column=c, sticky="nsew", padx=2, pady=2)
                boton.bind("<Button-1>", lambda _, a=accion: self.pulsar(a))
                if accion == "modo":
                    self.boton_modo = boton
        for c in range(5):
            self.columnconfigure(c, weight=1, uniform="col")

        self.bind("<Return>", lambda _: self.pulsar("="))
        self.bind("<KP_Enter>", lambda _: self.pulsar("="))
        self.bind("<Escape>", lambda _: self.pulsar("c"))
        self.pantalla.bind("<Key>", self.al_teclear)
        self.pantalla.focus_set()
        self.actualizar_estado()

    def al_teclear(self, evento):
        # Tras un resultado, un número nuevo empieza otra operación
        if self.recien_calculado and evento.char and evento.char.isprintable():
            if evento.char.isdigit() or evento.char in ".(":
                self.pantalla.delete(0, "end")
            else:
                self.pantalla.icursor("end")
            self.recien_calculado = False

    def actualizar_estado(self, mensaje=""):
        partes = ["DEG" if self.grados else "RAD"]
        if self.memoria:
            partes.append(f"M = {formatear(self.memoria)}")
        if mensaje:
            partes.append(mensaje)
        self.estado.set("   ".join(partes))

    def insertar(self, texto):
        if self.recien_calculado:
            # Operadores continúan sobre el resultado; lo demás lo sustituye
            if texto[0] not in "+−×÷^%":
                self.pantalla.delete(0, "end")
            else:
                self.pantalla.icursor("end")
            self.recien_calculado = False
        self.pantalla.insert("insert", texto)
        self.pantalla.xview_moveto(1)

    def calcular(self):
        expresion = self.pantalla.get().strip()
        if not expresion:
            return None
        try:
            resultado = evaluar(expresion, self.grados, self.ans)
        except ZeroDivisionError:
            self.actualizar_estado("Error: división entre cero")
        except OverflowError:
            self.actualizar_estado("Error: número demasiado grande")
        except (ValueError, TypeError):
            self.actualizar_estado("Error: fuera del dominio")
        except (SyntaxError, RecursionError, MemoryError):
            self.actualizar_estado("Error de sintaxis")
        else:
            self.ans = resultado
            self.historial.set(f"{expresion} =")
            self.pantalla.delete(0, "end")
            self.pantalla.insert(0, formatear(resultado))
            self.recien_calculado = True
            self.actualizar_estado()
            return resultado
        return None

    def pulsar(self, accion):
        self.pantalla.focus_set()
        if accion == "=":
            self.calcular()
        elif accion == "c":
            self.pantalla.delete(0, "end")
            self.historial.set("")
            self.recien_calculado = False
            self.actualizar_estado()
        elif accion == "del":
            self.recien_calculado = False
            pos = self.pantalla.index("insert")
            if pos > 0:
                self.pantalla.delete(pos - 1)
        elif accion == "modo":
            self.grados = not self.grados
            self.boton_modo.config(text="DEG" if self.grados else "RAD")
            self.actualizar_estado()
        elif accion == "mc":
            self.memoria = 0.0
            self.actualizar_estado()
        elif accion == "mr":
            if self.memoria:
                texto = formatear(self.memoria)
                self.insertar(f"({texto})" if self.memoria < 0 else texto)
        elif accion in ("m+", "m-"):
            valor = self.calcular()
            if valor is not None:
                self.memoria += valor if accion == "m+" else -valor
                self.actualizar_estado()
        else:
            self.insertar(accion)


if __name__ == "__main__":
    Calculadora().mainloop()