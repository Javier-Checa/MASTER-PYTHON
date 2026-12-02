## Ejercicio 71 ## 

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Almacenamiento temporal de los datos de la tabla 7 en un diccionario
datos_dict = {
    "modelo_auto": ["Toyota Corolla", "Peugeot 307", "Ford Focus", "BMW Serie 1", "Audi A5", "Nissan Altima", "Tesla Model 3"],
    "año": [2010, 2012, 2015, 2018, 2020, 2017, 2019],
    "precio": [4500, 5000, 11000, 30000, 38500, 11300, 39200],
    "kilometraje": [105000, 92000, 50000, 29000, 19300, 58350, 14500],
    "tipo_combustible": ["Gasolina", "Diésel", "Gasolina", "Diésel", "Gasolina", "Gasolina", "Eléctrico"],
    "potencia_cv": [132, 140, 290, 255, 220, 179, 283],
    "tamaño_motor": [1.8, 1.6, 3.5, 2.0, 2.0, 2.5, None]
}

# Creación del dataframe que contendrá los datos de la tabla 7
df = pd.DataFrame(datos_dict)

# Seleccionamos solo las columnas numéricas, ya que el cálculo de la matriz de correlación solo se puede hacer sobre columnas numéricas
cols_num = ["año", "precio", "kilometraje", "potencia_cv", "tamaño_motor"]
df_cols_num = df[cols_num]

# Calculamos la matriz de correlación de los datos del dataframe df
matriz_corr = df_cols_num.corr()

# Mostramos la matriz de correlación
print("La matriz de correlación de df:")
print(matriz_corr)

# Representamos gráficamente la matriz de correlación en forma de mapa de calor (heatmap) utilizando matplotlib
plt.figure(figsize=(10, 8))
sns.heatmap(matriz_corr, annot=True, cmap="coolwarm", linewidths=0.5)
plt.title("Mapa de Calor")
plt.show()

## Conclusiones
# Si el mapa de calor muestra una correlación cercana a 1, esto confirma que los autos más nuevos son más caros.
# Columna Precio-Kilometraje
# Si el mapa de calor muestra una correlación cercana a -1, esto indica que los autos con más kilometraje generalmente son más baratos.
# Columna Precio-Potencia en Caballos
# Una correlación positiva indica que los autos más potentes son más caros.
# Precio-Tamaño del Motor
# Una correlación positiva indica que los autos con motores más grandes son más caros.