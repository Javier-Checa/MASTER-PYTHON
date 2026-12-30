from django.shortcuts import render

# Create your views here.
def page(request, "pages/page.html", {

    "page": "Hola Mundo desde la app Pages"
})