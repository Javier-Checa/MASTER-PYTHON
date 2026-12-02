## Ejercicio 73 ## 

class Libro:
    def __init__(self, titulo, autor, num_serie):
        # Creación de los diferentes atributos de la clase Libro
        self.titulo = titulo
        self.autor = autor
        self.num_serie = num_serie
        self.prestado = False
        # Verificación de si el número de serie es válido
        if isinstance(num_serie, int) and len(str(num_serie)) == 6:
            self.num_serie = num_serie
        # Si no es válido
        else:
            # Lanzar un error de tipo TypeError
            raise TypeError(f"El número de serie '{self.num_serie}' del libro '{self.titulo}' no es válido")

    def __repr__(self):
        # Representación en forma de cadena del objeto Libro
        return f"El libro es '{self.titulo}', pertenece a {self.autor} y tiene el siguiente número de serie: {self.num_serie}"

class Biblioteca:
    def __init__(self):
        # Creación del atributo de la clase Biblioteca
        self.libros = {}

    def anadir_libro(self, libro):
        # Si el número de serie existe en la biblioteca
        if libro.num_serie in self.libros:
            # Entonces mostramos un mensaje informando al usuario
            print(f"El libro '{libro.titulo}' ya existe en la biblioteca.")
        # De lo contrario
        else:
            # Agregamos este libro a la biblioteca
            self.libros[libro.num_serie] = libro
            # Notificamos al usuario que el libro ha sido agregado
            print(f"El libro '{libro.titulo}' con el número de serie {libro.num_serie} ha sido agregado correctamente a la biblioteca.")

    def prestar_libro(self, num_serie):
        # Verificamos si el libro a prestar existe en la biblioteca
        if num_serie not in self.libros:
            # Si no existe, mostramos un mensaje
            print(f"La biblioteca no contiene un libro con el número de serie {num_serie}.")
        # Si el libro existe y no ha sido prestado    
        elif not self.libros[num_serie].prestado:
            # Entonces lo prestamos cambiando el estado de prestado a True
            self.libros[num_serie].prestado = True
            print(f"El libro con el número de serie {num_serie} ha sido prestado exitosamente.")
        # Si el libro ya ha sido prestado    
        else:
            # Mostramos un mensaje informando que ya fue prestado
            print(f"El libro ya ha sido prestado.")
    
    def devolver_libro(self, num_serie):
        # Verificamos si el libro a devolver pertenece a la biblioteca
        if num_serie in self.libros:
            # Si pertenece a la biblioteca, verificamos si fue prestado
            if not self.libros[num_serie].prestado:
                # Mostramos un mensaje
                print(f"El libro '{self.libros[num_serie].titulo}' nunca fue prestado.")
            # Si fue prestado
            else:
                # Notificamos que el usuario ha devuelto el libro y cambiamos el estado de prestado
                self.libros[num_serie].prestado = False
                print(f"El libro '{self.libros[num_serie].titulo}' ha sido devuelto exitosamente.")
        # Si el número de serie no existe en la lista de libros de la biblioteca
        else:
            # Mostramos un mensaje
            print("Este libro no pertenece a la biblioteca.")

    def __repr__(self):
        # Si la biblioteca contiene libros
        if self.libros:
            print("Lista de libros disponibles:")
            # Mostramos todos los libros disponibles en la biblioteca
            for libro in self.libros.values():
                # Si el libro no ha sido prestado
                if not libro.prestado:
                    print(libro)
        else:
            print("No hay libros disponibles en la biblioteca.")
        return "" 

# Ejemplos de pruebas / Casos de uso
# Creación de un objeto de la clase Biblioteca
biblioteca_regional = Biblioteca()

# Creación de varios objetos de la clase Libro
cien_ejercicios_python = Libro("100 Ejercicios Python", "Laurentine Masson", 159417)
treinta_ejercicios_python = Libro("30 Ejercicios Python POO", "Laurentine Masson", 200147)
harry_potter = Libro("Harry Potter y la Piedra Filosofal", "J.K. Rowling", 138514)

# Agregar varios libros a la biblioteca
biblioteca_regional.anadir_libro(cien_ejercicios_python)
biblioteca_regional.anadir_libro(treinta_ejercicios_python)
biblioteca_regional.anadir_libro(harry_potter)

# Prestar varios libros en la biblioteca
biblioteca_regional.prestar_libro(159417)
biblioteca_regional.prestar_libro(200147)

# Libros disponibles actualmente en la biblioteca
print("\nLibros disponibles en la biblioteca:")
print(biblioteca_regional)

# Devolver los libros prestados a la biblioteca
biblioteca_regional.devolver_libro(159417)
biblioteca_regional.devolver_libro(200147)
biblioteca_regional.devolver_libro(138514)
biblioteca_regional.devolver_libro(138511)  # número de serie inexistente

# Creación de un objeto de la clase Libro con un número de serie incorrecto
el_principito = Libro("El Principito", "Antoine de Saint-Exupéry", 5147914)