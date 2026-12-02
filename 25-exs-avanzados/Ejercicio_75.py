## Ejercicio 75 ## 

# Definimos la variable que contendrá la suma total de los salarios en la empresa
salario_total_empresa = 0

class Empleado:
    def __init__(self, id, nombre, funcion, salario):
        # Inicialización de los atributos
        self.id = id
        self.nombre = nombre
        self.funcion = funcion
        self.salario = salario

    def aumentar_salario(self, cantidad):
        # Verificamos si "cantidad" es un número entero
        if isinstance(cantidad, int):
            # Si es así, aumentamos el salario
            self.salario += cantidad
            # Definimos la variable salario_total_empresa como global para poder modificarla
            global salario_total_empresa
            # Añadimos la cantidad a la variable global
            salario_total_empresa += cantidad
        # Si "cantidad" no es un número entero
        else:
            # Mostramos un mensaje
            return "La cantidad de aumento de salario no es válida."
        
    def modificar_funcion(self, nueva_funcion):
        # Modificamos la función actual del empleado
        self.funcion = nueva_funcion

    def mostrar_informacion(self):
        print("-"*20)
        print(f"Identificador de empleado: {self.id}")
        print(f"Nombre completo del empleado: {self.nombre}")
        print(f"Función del empleado: {self.funcion}")
        print(f"Salario del empleado: {self.salario:.2f} €")
      
class Empresa:
    def __init__(self, nombre_empresa):
        self.nombre_empresa = nombre_empresa
        self.lista_empleados = []

    def obtener_salario_total(self):
        global salario_total_empresa
        print(f"Salario total en la empresa {self.nombre_empresa}: {salario_total_empresa} €")
      
    def anadir_empleado(self, empleado):
        # Añadimos el empleado a la lista de empleados de la empresa
        self.lista_empleados.append(empleado)
        global salario_total_empresa
        salario_total_empresa += empleado.salario
     
    def eliminar_empleado(self, id):
        # Recorremos la lista de empleados
        for i, empleado in enumerate(self.lista_empleados):
            # Verificamos si el empleado encontrado es el empleado buscado
            if empleado.id == id:
                # Eliminamos al empleado de la lista usando su índice
                self.lista_empleados.pop(i)
                global salario_total_empresa
                # Restamos el salario del empleado eliminado del salario total de la empresa
                salario_total_empresa -= empleado.salario
                return True
        # Si no se encontró ningún empleado con el identificador proporcionado
        return "No existe ningún empleado asociado al identificador proporcionado."

    def info_function(self, funcion):
        # Recorremos todos los empleados
        for empleado in self.lista_empleados:
            # Si la función del empleado coincide con la función buscada
            if empleado.funcion == funcion:
                # Mostramos el nombre del empleado
                print(empleado.nombre)

    def mostrar_informacion_empleados(self):
        print(f"Lista de empleados actuales en la empresa {self.nombre_empresa}:")
        # Para cada empleado de la empresa
        for empleado in self.lista_empleados:
            # Mostramos su información
            empleado.mostrar_informacion()

# Ejemplos de pruebas / Casos de uso
# Creación de una instancia de la clase Empresa
service_and_co = Empresa("Service & Co")
empleado_1 = Empleado(9587, "Julien LeBreton", "Contable", 3000)
empleado_2 = Empleado(2354, "Sophie Leroux", "Directora de Marketing", 3950)
# Añadir empleados a la empresa
service_and_co.anadir_empleado(empleado_1)
service_and_co.anadir_empleado(empleado_2)
# Mostrar información del empleado 1
print("Información empleado 1: \n")
empleado_1.mostrar_informacion()
# Aumentar su salario en 1200 euros
empleado_1.aumentar_salario(1200)
# Modificar su función en la empresa
empleado_1.modificar_funcion("Analista Financiero")
# Mostrar su información nuevamente
print("\nInformación empleado 1 después de modificaciones:")
empleado_1.mostrar_informacion()
# Listar los nombres de las personas con la función "Analista Financiero"
print("\nEmpleados que tienen la función 'Analista Financiero':")
service_and_co.info_function("Analista Financiero")
print()
# Mostrar el salario total de la empresa
service_and_co.obtener_salario_total()
# Mostrar información de todos los empleados de la empresa
print("\nListado de empleados antes de la eliminación: ")
service_and_co.mostrar_informacion_empleados()
# Eliminar al empleado con el identificador 9587
service_and_co.eliminar_empleado(9587)
print("\nListado de empleados después de la eliminación: ")
# Mostrar información de todos los empleados después de la eliminación
service_and_co.mostrar_informacion_empleados()
# Mostrar el salario total de la empresa después de la eliminación de un empleado
print()
service_and_co.obtener_salario_total()