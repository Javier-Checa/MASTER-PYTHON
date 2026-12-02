## Ejercicio 74 ## 

class SitioWeb:
    def __init__(self):
        # Definición de los atributos de la clase SitioWeb
        self.articulos = []  # los artículos (blogs) que contendrá el sitio
        self.usuarios = {  # la lista de usuarios registrados en el sitio
            "Julien": {
                "contraseña": "julien123",  # contraseña de conexión
                "rol": "admin",  # su rol en el sitio
                "conectado": False  # activo / no activo
            },
            "Sophie": {
                "contraseña": "sophieauteur",
                "rol": "autor",
                "conectado": False
            },
            "Cassandra": {
                "contraseña": "c@ssandra",
                "rol": "editor",
                "conectado": False
            },
            "Daniel": {
                "contraseña": "autor222",
                "rol": "autor",
                "conectado": False
            }
        }
        
    def conectar_usuario(self, nombre_usuario, contraseña):
        # Verificamos si el usuario que desea conectarse está registrado y si la contraseña es correcta
        if nombre_usuario in self.usuarios and self.usuarios[nombre_usuario]["contraseña"] == contraseña:
            # Modificamos el estado de conexión del usuario
            self.usuarios[nombre_usuario]["conectado"] = True
            # Mostramos un mensaje informando que el usuario se ha conectado con éxito
            print(f"El/la usuario/a '{nombre_usuario}' se ha conectado exitosamente.")
            return True
        # De lo contrario
        else:
            # Mostramos un mensaje informando que no logró conectarse
            print(f"El/la usuario/a '{nombre_usuario}' no logró conectarse.")
            return False

    def desconectar_usuario(self, nombre_usuario):
        # Verificamos si el usuario en cuestión está conectado
        if self.usuarios[nombre_usuario]["conectado"]:
            # Mostramos un mensaje de desconexión
            print(f"El/la usuario/a {nombre_usuario} se ha desconectado exitosamente.")
            # Modificamos el estado del usuario
            self.usuarios[nombre_usuario]["conectado"] = False
        # Si no está conectado y quiere desconectarse
        else:
            # Mostramos un mensaje indicando que no estaba conectado
            print(f"El/la usuario/a {nombre_usuario} no estaba conectado/a.")

    def obtener_usuarios_conectados(self):
        # Inicializamos una lista vacía que contendrá a los usuarios conectados
        usuarios_conectados = []
        # Para cada usuario registrado en el sitio
        for usuario in self.usuarios:
            # Verificamos si está conectado
            if self.usuarios[usuario]["conectado"]:
                # Si lo está, lo añadimos a la lista de usuarios conectados
                usuarios_conectados.append(usuario)
        # Si la lista está vacía
        if not usuarios_conectados:
            # Entonces ningún usuario está conectado en el sitio
            return f"No hay usuarios conectados actualmente en el sitio."
        # Si la lista no está vacía
        else:
            # Mostramos los usuarios conectados en el sitio
            return f"Usuarios actualmente conectados: {usuarios_conectados}."
            
    def crear_articulo(self, titulo, contenido, nombre_usuario):
        # Verificamos si el usuario que quiere crear el artículo está conectado y tiene el rol de autor
        if self.usuarios[nombre_usuario]["conectado"] == True and self.usuarios[nombre_usuario]["rol"] == "autor":
            # Si es así, creamos el artículo en el sitio web y lo almacenamos en la lista de artículos del sitio
            self.articulos.append({"titulo": titulo, "contenido": contenido, "autor": nombre_usuario})
            # Mostramos un mensaje
            print(f"El artículo '{titulo}' ha sido creado por el/la usuario/a '{nombre_usuario}'")
        # De lo contrario (si no está conectado o no tiene el rol de autor)
        else:
            # Mostramos un mensaje indicando que no está autorizado a crear artículos
            print(f"El/la usuario/a '{nombre_usuario}' no está autorizado/a a crear artículos.")
    
    def modificar_articulo(self, titulo, nuevo_contenido, nombre_usuario):
        # Recorremos todos los artículos registrados en el sitio
        for articulo in self.articulos:
            # Verificamos que el artículo que vamos a modificar coincida con el título y que el usuario esté conectado y tenga derechos de modificación
            if self.usuarios[nombre_usuario]["conectado"] == True and articulo["titulo"] == titulo and (articulo["autor"] == nombre_usuario or self.usuarios[nombre_usuario]["rol"] == "admin" or self.usuarios[nombre_usuario]["rol"] == "editor"):
                # Modificamos el contenido del artículo encontrado
                articulo["contenido"] = nuevo_contenido
                # Mostramos un mensaje confirmando la modificación
                print(f"El artículo '{titulo}' ha sido modificado por el/la usuario/a '{nombre_usuario}'.")
                return
        # Si no encontramos el artículo o el usuario no tiene derechos
        # Mostramos un mensaje
        print(f"El artículo '{titulo}' no existe o el/la usuario/a '{nombre_usuario}' no está autorizado/a a modificarlo.")
    
    def eliminar_articulo(self, titulo, nombre_usuario):
        # Recorremos todos los artículos registrados en el sitio
        for i, articulo in enumerate(self.articulos):
            # Verificamos que el usuario esté conectado y sea el autor o administrador
            if self.usuarios[nombre_usuario]["conectado"] == True and articulo["titulo"] == titulo and (articulo["autor"] == nombre_usuario or self.usuarios[nombre_usuario]["rol"] == "admin"):
                # Eliminamos el artículo  
                del self.articulos[i]
                # Mostramos un mensaje informando que el artículo ha sido eliminado
                print(f"El artículo '{titulo}' ha sido eliminado por el/la usuario/a '{nombre_usuario}'.")
                return
        # Si las condiciones no se cumplen
        # Mostramos un mensaje
        print(f"El artículo '{titulo}' no existe o el/la usuario/a '{nombre_usuario}' no está autorizado/a a eliminarlo.")

# Ejemplos de pruebas / Casos de uso
# Creación de una instancia de la clase SitioWeb
blog_fitness = SitioWeb()
# Lista de usuarios conectados actualmente
print(blog_fitness.obtener_usuarios_conectados())
# Conexión de los usuarios
blog_fitness.conectar_usuario("Julien", "julien123")
blog_fitness.conectar_usuario("Sophie", "sophieautor")
blog_fitness.conectar_usuario("Cassandra", "c@ssaandra")
blog_fitness.conectar_usuario("Cassandra", "c@ssandra")
# Creación de artículos
blog_fitness.crear_articulo("Perder Grasa Abdominal", "Contenido1", "Sophie")
blog_fitness.crear_articulo("Fortalecer los Músculos", "Contenido2", "Cassandra")
# Modificación de artículos
blog_fitness.modificar_articulo("Perder Grasa Abdominal", "Contenido1_modificado", "Cassandra")
# Eliminación de artículos
blog_fitness.eliminar_articulo("Perder Grasa Abdominal", "Cassandra")
blog_fitness.eliminar_articulo("Perder Grasa Abdominal", "Julien")
# Desconexión de los usuarios
blog_fitness.desconectar_usuario("Cassandra")
blog_fitness.desconectar_usuario("Sophie")
blog_fitness.desconectar_usuario("Sophie")
# Lista de usuarios conectados después de la desconexión
print(blog_fitness.obtener_usuarios_conectados())