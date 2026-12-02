## Ejercicio 13 ##
## Versión con namedTuple
import json
from collections import namedtuple

# Definir el NamedTuple para los empleados
Empleado = namedtuple('Empleado', ['num', 'nombre_completo', 'funcion', 'edad', 'salario'])

def leer_archivo_json(archivo):
    """función para leer un archivo JSON"""
    with open(archivo, 'r') as f:
        empleados_dict = json.load(f)['empleados']
    ## lista por comprensión de las diferentes instancias de namedTuple
    return [Empleado(**empleado) for empleado in empleados_dict]

def actualizar_archivo_json(nombre_archivo, empleados):
    """
    función que permite actualizar el archivo JSON
    tras las diferentes modificaciones
    """
    with open(nombre_archivo, 'w') as f:
        ## conversión a una lista de diccionarios para insertar en el archivo JSON
        empleados_dict = [empleado._asdict() for empleado in empleados]
        json.dump({"empleados": empleados_dict}, f, indent=4)

def cambiar_funcion_empleado(empleados, num, nueva_funcion):
    """función que permite cambiar la función del empleado"""
    ## reemplazar la función del empleado en la instancia de namedTuple relativa al número del empleado
    empleados = [empleado._replace(funcion=nueva_funcion) if empleado.num == num else empleado for empleado in empleados]
    return empleados

def aumento_sueldo_por_porcentaje(empleados, num, porcentaje):
    """aumento del salario por porcentaje"""
    ## aumentar el salario en la instancia namedTuple correspondiente al num del empleado
    empleados = [empleado._replace(salario=round(empleado.salario * (1 + porcentaje / 100), 2)) if empleado.num == num else empleado for empleado in empleados]
    return empleados

def mostrar_empleados_por_sueldo_ascendente(empleados):
    """
    función que permite mostrar a los empleados ordenados por salario
    ascendente
    """
    empleados_ordenados = sorted(empleados, key=lambda x: x.salario)
    ## mostrar la información del empleado
    for empleado in empleados_ordenados:
        print(f"Num: {empleado.num} ; Nombre: {empleado.nombre_completo} ; Edad: {empleado.edad} ; Función: {empleado.funcion} ; Salario: {empleado.salario}")

if __name__ == '__main__':
    nombre_archivo = 'ejercicio13.json'
    
    # Lectura del archivo
    empleados = leer_archivo_json(nombre_archivo)
    print(empleados)
    # Aumentar el salario en un 8% del número 236417
    empleados = aumento_sueldo_por_porcentaje(empleados, 236417, 8)
    
    # Cambiar la función del empleado 184369 a Directora comercial
    empleados = cambiar_funcion_empleado(empleados, 184369, "Directora comercial")
    
    # Actualizar los cambios en el mismo archivo JSON
    actualizar_archivo_json(nombre_archivo, empleados)
    
    # Mostrar a los empleados en orden ascendente según el salario
    mostrar_empleados_por_sueldo_ascendente(empleados)

###################################################################

###################################################################
## Ejercicio 13 ###### 2ª versión ##########################
###################################################################

import json

def leer_archivo_json(archivo):
    """función para leer un archivo JSON"""
    with open(archivo, 'r') as f:
        return json.load(f)['empleados']

def actualizar_archivo_json(nombre_archivo, empleados):
    """
    función que permite actualizar el archivo JSON
    tras las diferentes modificaciones
    """
    with open(nombre_archivo, 'w') as f:
        json.dump({"empleados": empleados}, f, indent=4)

def cambiar_funcion_empleado(empleados, num, nueva_funcion):
    """función que permite cambiar la función del empleado"""
    for empleado in empleados:
        # seleccionar al empleado utilizando su número
        if empleado['num'] == num:
            # modificar la función del empleado
            empleado['funcion'] = nueva_funcion
            break

def aumento_sueldo_por_porcentaje(empleados, num, porcentaje):
    """aumento del salario por porcentaje"""
    for empleado in empleados:
        # seleccionar al empleado en cuestión
        if empleado['num'] == num:
            # aumentar el salario según el porcentaje definido
            empleado['salario'] += round(empleado['salario'] * (porcentaje / 100), 2)
            break

def mostrar_empleados_por_sueldo_ascendente(empleados):
    """
    función que permite mostrar a los empleados ordenados por salario
    ascendente
    """
    # ordenar la lista de empleados basándose en el valor del
    # atributo 'salario'
    empleados_ordenados = sorted(empleados, key=lambda x: x['salario'])
    # recorrer todos los empleados existentes en el archivo JSON
    for empleado in empleados_ordenados:
        print(f"Num: {empleado['num']} ; Nombre: {empleado['nombre_completo']} ; Edad: {empleado['edad']} ; Función: {empleado['funcion']} ; Salario: {empleado['salario']}")

if __name__ == '__main__':
    nombre_archivo = 'ejercicio13.json'
    
    # Lectura del archivo
    empleados = leer_archivo_json(nombre_archivo)
    # Aumentar el salario en un 8% del número 236417
    aumento_sueldo_por_porcentaje(empleados, 236417, 8)
    
    # Cambiar la función del empleado 184369 a Directora comercial
    cambiar_funcion_empleado(empleados, 184369, "Directora comercial")
    
    # Actualizar los cambios en el mismo archivo JSON
    actualizar_archivo_json(nombre_archivo, empleados)
    
    # Mostrar a los empleados en orden ascendente según el salario
    mostrar_empleados_por_sueldo_ascendente(empleados)