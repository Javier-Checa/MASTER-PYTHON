## Ejercicio 81

import random
from smtplib import SMTP # Protocolo de transferencia de correo simple

#### OPCIONAL #####
## Protocolo SMTP para enviar correos electrónicos
# correo_plataforma = "ejemplo@gmail.com"
# contraseña_correo = "ejemplocontraseña"
# try:
#     correo = SMTP("smtp.gmail.com",587)
#     correo.ehlo()
#     correo.starttls()
#     correo.login(correo_plataforma,contraseña_correo)
#     print("¡Autenticación exitosa!")
# except Exception as err:
#     print("Problema de autenticación: ", err)
####################
class Producto:
    def __init__(self, nombre, precio): 
        self.nombre = nombre  # nombre del producto
        self.precio = precio  # precio del producto

class Plataforma:
    def __init__(self):
        self.carrito = {}  # carrito de compras para almacenar los productos
        self.precio_total = 0  # precio total del carrito de compras

    #### OPCIONAL ####
    # def enviar_correo(self, usuario, mensaje): # Para enviar correos electrónicos
    #     try:
    #         correo.sendmail(correo_plataforma, usuario.email, mensaje)
    #         print("El correo electrónico fue enviado exitosamente.")
    #     except Exception as e:
    #         print("No se pudo enviar el correo electrónico.")
    ###################
    def agregar_al_carrito(self, producto, cantidad):
        self.carrito[producto.nombre] = cantidad  # agregar el producto al carrito
        self.precio_total += cantidad * producto.precio  # calcular el precio total del producto
        # Mostrar
        print(f"El precio total del carrito es: {self.precio_total}€")
        print(f"Estado actual del carrito: {self.carrito}")

    def procesar_pago(self, usuario):
        # Si el saldo contiene suficiente dinero para pagar los productos del carrito
        if usuario.saldo >= self.precio_total:
            # Entonces, se genera aleatoriamente un código de pedido entre 100 y 5000
            self.codigo_pedido = random.randint(100, 5000)  # Para el código de pedido aleatorio
            print("-" * 20)
            # Se confirma el pago mostrando / enviando un mensaje al cliente
            print("Paso 1: Confirmación de pago")
            mensaje = f"Hola {usuario.nombre}. Su pedido n°{self.codigo_pedido} por un monto de {self.precio_total}€ ha sido recibido. \nSu pedido será entregado pronto en la dirección {usuario.direccion}."
            print(mensaje)
            # return self.enviar_correo(usuario, mensaje)
        # Si el saldo no es suficiente
        else:
            # El pago es rechazado
            print("Pago rechazado. Por favor, recargue su saldo para completar el pago.")

    def enviar_paquete(self, usuario):
        print("-" * 20)
        # Se notifica al cliente tras el envío del pedido
        print("Paso 2: Envío del pedido")
        mensaje = f"Hola {usuario.nombre}. Su pedido ha sido enviado a la dirección '{usuario.direccion}'. Recibirá el paquete en un plazo de 2/3 días."
        print(mensaje)
        # return self.enviar_correo(usuario, mensaje) ## opcional

    def entregar_paquete(self, usuario):
        print("-" * 20)
        # Se notifica al cliente tras la entrega del pedido
        print("Paso 3: Entrega del pedido")
        mensaje = f"Hola {usuario.nombre}. Su pedido ha sido entregado a la dirección '{usuario.direccion}'."
        print(mensaje)
        # return self.enviar_correo(usuario, mensaje) ## opcional

class Usuario:
    def __init__(self, nombre, direccion, email, saldo):
        self.nombre = nombre  # nombre del usuario / cliente
        self.direccion = direccion  # dirección del usuario / cliente
        self.email = email  # correo electrónico del usuario / cliente
        self.saldo = saldo  # saldo del usuario / cliente

## Ejemplos de pruebas / Casos de uso
cliente_1 = Usuario("Julien", "93 boulevard de la victoria", "julien@gmail.com", 100)
# Creación de nuevos productos en la plataforma de comercio electrónico
camiseta = Producto("camiseta", 13)
pantalon = Producto("pantalón", 7)
# Creación de la plataforma
Plataforma = Plataforma()
# Agregar productos al carrito
Plataforma.agregar_al_carrito(camiseta, 5)
Plataforma.agregar_al_carrito(pantalon, 4)
# Procesar el pago
Plataforma.procesar_pago(cliente_1)
# Enviar el paquete
Plataforma.enviar_paquete(cliente_1)
# Entregar el paquete
Plataforma.entregar_paquete(cliente_1)