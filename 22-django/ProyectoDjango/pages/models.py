from django.db import models

# Create your models here.
class Page(models.Model):
    title = models.CharField(max_lenght=50, verbose_name= "Título")
    content = models.TextField(verbose_name="Contenido")
    slug = 
    public =
    created_at =
    updated_at =