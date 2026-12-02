## Ejercicio 77 ## 

class Producto:
    def __init__(self, nombre, precio, cantidad):
        self.nombre = nombre
        # Verificamos si el precio es un valor numérico
        if isinstance(precio, float) or isinstance(precio, int):
            self.precio = precio
        # De lo contrario
        else:
            print("El precio ingresado no es válido.")
        # Verificamos si la cantidad es un valor numérico
        if isinstance(cantidad, float) or isinstance(cantidad, int):
            self.cantidad = cantidad
        # De lo contrario
        else:
            print("La cantidad ingresada no es válida")

    def __repr__(self):
        # Representación del objeto Producto en forma de cadena
        return f"El producto {self.nombre} está en stock con una cantidad de {self.cantidad} a un precio de {self.precio}€"


class Inventario:
    def __init__(self):
        self.productos = {} 
    def buscar_producto(self, nombre):
        # Si el producto está en stock
        if nombre in self.productos:
            print(f"El producto '{nombre}' existe en stock")
        # Si no está en stock
        else:
            print(f"El producto '{nombre}' no existe en stock")
    
    def anadir_producto(self, producto):
        # Si el producto ya está en stock
        if producto.nombre in self.productos:
            # Mostramos un mensaje
            print(f"El producto '{producto.nombre}' ya existe en el inventario.")
        # Si no está en stock
        else:
            # Agregamos el producto al inventario
            self.productos[producto.nombre] = producto
            # Luego mostramos un mensaje
            print(f"El producto '{producto.nombre}' ha sido agregado exitosamente al inventario.")

    def vender_producto(self, nombre, cantidad):
        # Si el producto no está en stock
        if nombre not in self.productos:
            # No podemos venderlo, por lo que simplemente mostramos un mensaje
            print(f"El producto {nombre} no está disponible en stock.")
            return
        # Si la cantidad solicitada por el cliente es mayor a la disponible en stock
        if self.productos[nombre].cantidad < cantidad:
            # Mostramos un mensaje informando al cliente la cantidad restante
            print(f"La cantidad disponible para el producto '{nombre}' no es suficiente. Solo quedan {self.productos[nombre].cantidad} unidades en stock.")
            return
        # Si la cantidad es suficiente, la deducimos del stock
        self.productos[nombre].cantidad -= cantidad
        # Luego mostramos un mensaje
        print(f"{cantidad} unidades del producto '{nombre}' han sido vendidas exitosamente.")

    def actualizar_stock(self, nombre, cantidad):
        # Si el producto no está en el inventario
        if nombre not in self.productos:
            # Mostramos un mensaje
            print(f"El producto '{nombre}' no está disponible en el inventario.")
            return
        # Si el producto está en el inventario, actualizamos su cantidad
        self.productos[nombre].cantidad += cantidad
        print(f"La cantidad en stock para el producto '{nombre}' ha sido actualizada. Nueva cantidad: {self.productos[nombre].cantidad}")

    def ver_inventario(self):
        # Si no hay productos en el inventario
        if not self.productos:
            # Mostrar un mensaje
            print("El inventario está vacío.")
            return
        print("-"*20)
        print("Resumen del inventario actual:")
        # Si hay productos, mostramos la información de cada uno
        for producto in self.productos.values():
            print(producto)
        print("-"*20)

# Ejemplos de pruebas / Casos de uso
# Creación de instancias de la clase Producto
short = Producto("Short", 9, 475)
gorra = Producto("Gorra", 4, 215)
camiseta = Producto("Camiseta", 19, 300)

inventario = Inventario()
inventario.anadir_producto(short)
inventario.anadir_producto(gorra)
inventario.anadir_producto(camiseta)
inventario.buscar_producto("Gorra")
inventario.buscar_producto("Jeans")
inventario.vender_producto("Gorra", 120)
print(gorra)
inventario.actualizar_stock("Gorra", 800)
inventario.ver_inventario()