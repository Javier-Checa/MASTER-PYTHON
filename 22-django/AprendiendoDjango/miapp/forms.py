from django import forms

class FormArticle(forms.Form):
    
    title = forms.CharField(
        label="Título",
        max_length=80,
        required=False,
        widget=forms.TextInput(
            attrs={
                'placeholder': "Introduzca el título del artículo aquí",
                'class': "titulo_form_article"
            }
        )

    )

    content = forms.CharField(
        label="Contenido",
        widget=forms.Textarea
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