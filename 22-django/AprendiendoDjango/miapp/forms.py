from django import forms

class FormArticle(forms.Form):
    
    title = forms.CharField(
        label="Título"     
    )

    content = forms.Textarea(
        label="Contenido"
        )
