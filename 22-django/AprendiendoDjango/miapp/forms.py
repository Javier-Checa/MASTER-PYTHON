from django import forms
from django.core import validators

class FormArticle(forms.Form):
    
    title = forms.CharField(
        label="Título",
        max_length=80,
        required=True,
        widget=forms.TextInput(
            attrs={
                'placeholder': "Introduzca el título del artículo aquí",
                'class': "titulo_form_article"
            }
        ),
        validators=[
            validators.MinLengthValidator(6, "El título es demasiado corto"),
            validators.RegexValidator(r'^[A-Za-z0-9ñÑáéíóúÁÉÍÓÚ&% ]+$', "El título contiene caracteres no permitidos", "invalid_title")
        ]

    )

    content = forms.CharField(
        label="Contenido",
        widget=forms.Textarea,
        validators=[validators.MaxLengthValidator(25, "El contenido es demasiado largo")]
    )

    content.widget.attrs.update({
        'placeholder': "Introduzca el contenido del artículo aquí",
        'class': 'contenido_form_article',
        'id': 'contenido_form'
    })

    public_options = [
        (0, "No"),
        (1, "Sí")
    ]
    
    
    public = forms.TypedChoiceField(
        label = "¿Publicado?",
        choices = public_options
    )