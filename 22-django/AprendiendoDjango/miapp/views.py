from django.shortcuts import render, HttpResponse, redirect
from miapp.models import Article
from django.db.models import Q
from miapp.forms import FormArticle
from django.contrib import messages

# Crea tu vista aquí.
# MVC = Modelo Vista Controlador -> Acciones (métodos)
# MVT = Modelo Template Vista -> Acciones (métodos)

layout = """
<h1>Sitio Web con Django | Javier Checa</h1>
<hr/>
<ul>
    <li> 
        <a href="/inicio">Inicio</a> 
    </li>
    <li> 
        <a href="/hola-mundo">Hola Mundo</a> 
    </li>
    <li> 
        <a href="/tictactoe">Tic Tac Toe</a> 
    </li>
    <li> 
        <a href="/pagina-pruebas">Página de pruebas</a> 
    </li>
    <li> 
        <a href="/contacto">Contacto</a> 
    </li>         
</ul>
<hr/>

"""

def index(request):
    
    """
    html = ""
        <h1>Proyecto Web con Django</h1>
        <p>Creado por Javier Checa</p>
        <p>Estamos en la ruta: <strong>/</strong></p>
        <br>
        <p> Años hasta el 2050: </p>
        <ul>
    ""
    year = 2026
        
    while year <= 2050:
            if year % 2 == 0:           
                html += f"<li>{str(year)}</li>"
            year += 1
            
    html += "</ul>"
    """
    
    year = 2026
    hasta = range(year,2051)
        
    nombre = "Javier Checa Martínez"
    lenguajes = ['Python', 'JavaScript', 'C#', 'Java', 'PHP', 'C++', 'Ruby', 'Go']    
    #lenguajes = [] 
        
    return render(request, "index.html", {
        'title' : 'Página Landing',
        'mi_variable' : 'Soy un dato que está en la vista',
        'nombre' : nombre,
        'lenguajes' : lenguajes,
        'years' : hasta
    })


def tictactoe(request):
    # Ruta absoluta de tu archivo HTML del juego
    ruta_archivo = r"c:/wamp64/www/master-python/34-tictactoe/tres_en_raya_interactivo.html"
    
    try:
        # Abrimos y leemos el archivo HTML externo
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            contenido_html = archivo.read()
        return HttpResponse(layout + contenido_html)
    except FileNotFoundError:
        return HttpResponse("<h1>Error: No se encontró el archivo del juego Tic Tac Toe en la ruta especificada.</h1>", status=404)

def hola_mundo(request):
    return render(request, "hola_mundo.html")


def pagina(request, redirigir=0):
    
    if redirigir == 1:
        return redirect('contacto', nombre="Javier", apellidos="Checa")
    
    return render(request, "pagina.html", {
        'texto' : 'Este es mi texto enviado desde la vista',
        'lista' : ['uno', 'dos', 'tres', 'cuatro', 'cinco']
        })


def contacto(request, nombre="", apellidos=""):
    html = ""
    
    if nombre or apellidos:
        html += f"<p>El nombre completo es: </p>"
        html += f"<h3><strong>{nombre} {apellidos}</strong></h3>"
     
    return HttpResponse(layout + f"<h2>Contacto</h2>" + html)


def crear_articulo(request, title, content, public):
    articulo = Article(
        title = title,
        content = content,
        public = public
    )

    articulo.save()
    
    return HttpResponse(f"Artículo creado: {articulo.title} - {articulo.content}")


def save_article(request):
    
    if request.method == 'POST':

        title = request.POST['title']
        content = request.POST['content'] 
        public = request.POST['public']

        articulo = Article(
            title = title,
            content = content,
            public = public
            )
        articulo.save()

        return HttpResponse(f"Artículo creado: {articulo.title} - {articulo.content}")
    
    else:
        return HttpResponse("<h2>No se ha podido crear el artículo</h2>")


def create_article(request):

    return render(request, "create_article.html")


def create_full_article(request):

    if request.method == "POST":

        formulario = FormArticle(request.POST)

        if formulario.is_valid():
            data_form = formulario.cleaned_data

            title = data_form['title']
            content = data_form['content']
            public = data_form['public']

            articulo = Article(
                title = title,
                content = content,
                public = public
            )

            articulo.save()

            # Crear mensaje flash (sesión que sólo se muestra una vez)
            messages.success(request, f"Artículo creado: {articulo.id} - {articulo.title}")

            return redirect('articulos')
            # return HttpResponse(articulo.title + " - " + articulo.content + " - " + str(articulo.public))

    else:
       formulario = FormArticle()

    return render(request, "create_full_article.html", {
        'form' : formulario
    })


def articulo(request):

    try:
        articulo = Article.objects.get(title="Pantalla IPS 32 pulgadas", public=True)
        response = f"<h3>Artículo: <br/>{articulo.id}. {articulo.title}</h3>"
    
    except:
        response = "<h3>Artículo no encontrado</h3>"

    return HttpResponse(response)   


def editar_articulo(request, id):

    articulo = Article.objects.get(pk=id)

    articulo.title = "Muñeco Batman 25 cm"
    articulo.content = "Reproducción de Batman en tamaño de 25 cm articulado"
    articulo.public = True

    articulo.save()

    return HttpResponse(f"Artículo {articulo.id} actualizado: {articulo.title} - {articulo.content}")


def articulos(request):

    articulos = Article.objects.filter(public=True).order_by('id')

    """
    articulos = Article.objects.filter(id__gte=3, title__contains="art").order_by('id')

    articulos = Article.objects.filter(
        Q(title__contains="2") | Q(public=False)
            )

     articulos = Article.objects.filter(
                                    title="Articulo"  
                                ).exclude(
                                    public=True
                                )
    
    articulos = Article.objects.raw("SELECT * FROM miapp_article WHERE title='Articulo' AND public=1")
    """
    return render(request, "articulos.html", {
        'articulos' : articulos
    })


def borrar_articulo(request, id):

    articulo = Article.objects.get(pk=id)

    articulo.delete()

    return redirect('articulos')
