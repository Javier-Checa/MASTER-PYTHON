## Ejercicio 62 ## 

import pandas as pd

# Datos para la Tabla 1 : Información de empleado
datos_tabla1 = {
    'nombre_empleado': ['Julien', 'Alice', 'Robert', 'Marie', 'Jerôme'],
    'apellido_empleado': ['Lepont', 'Ducandas', 'Martin', 'Beautemps', 'Wagner'],
    'departamento': ['RRHH', 'Marketing', 'Informática', 'Finanzas', 'Ventas'],
    'salario': [50000, 60000, 70000, 65000, 55000]
}

# Datos para la Tabla 2 : Experiencia y Contacto del empleado
datos_tabla2 = {
    'nombre_empleado': ['Julien', 'Alice', 'Robert', 'Marie'],
    'apellido_empleado': ['Lepont', 'Ducandas', 'Martin', 'Beautemps'],
    'email': ['julien.lepont@ejemplo.com', 'alice.ducandas@ejemplo.com', 'robert.martin@ejemplo.com', 
              'marie.beautemps@ejemplo.com'],
    'edad': [29, 31, 43, 34],
    'años_experiencia': [5, 8, 20, 12]
}

# Datos para la Tabla 3 : Desempeño del empleado
datos_tabla3 = {
    'nombre_empleado': ['Julien', 'Alice', 'Robert'],
    'apellido_empleado': ['Lepont', 'Ducandas', 'Martin'],
    'rango': ['Senior', 'Manager', 'Líder'],
    'puntaje': [8.5, 7, 5]
}

# Creación de los DataFrames respectivos para las tres tablas de datos
df_tabla1 = pd.DataFrame(datos_tabla1)
df_tabla2 = pd.DataFrame(datos_tabla2)
df_tabla3 = pd.DataFrame(datos_tabla3)

# Fusión de las tablas
df_fusion_tmp = pd.merge(df_tabla1, df_tabla2, on = ['nombre_empleado', 'apellido_empleado'], how = 'outer')
df_fusion = pd.merge(df_fusion_tmp, df_tabla3, on = ['nombre_empleado', 'apellido_empleado'], how = 'outer')

# Creación de la columna 'eval_categoria_desempeño'
def clasificacion_desempeño(puntaje):
    """
    Función que clasifica el puntaje
    """
    if puntaje >= 8:
        return 'Excelente'
    elif 6 <= puntaje <= 7:
        return 'Bueno'
    elif 4 <= puntaje <= 5:
        return 'Regular'
    elif puntaje <= 3:
        return 'Malo'
    else:
        return 'Desconocido'

df_fusion['eval_rend_categoria'] = df_fusion['puntaje'].apply(clasificacion_desempeño)

# Reemplazo de valores faltantes por "Desconocido"
df_fusion.fillna('Desconocido', inplace=True)

# Mostrar el DataFrame final
df_fusion.head(10)