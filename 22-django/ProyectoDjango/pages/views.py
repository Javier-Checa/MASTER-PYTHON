from django.shortcuts import render
from .models import Page

# Create your views here.
def page(request):
    
    return render(request, "pages/page.html", {
    "title": "Página individual",
    "page": "Hola Mundo desde la app Pages"
})