from django import forms
from .models import Post


class AutorForm(forms.Form):
    nombre = forms.CharField(max_length=40)
    email = forms.EmailField()


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['titulo', 'subtitulo', 'contenido', 'genero', 'genero_otro', 'formato', 'archivo', 'imagen']
        labels = {
            'titulo': 'Título',
            'subtitulo': 'Subtítulo',
            'contenido': 'Contenido',
            'genero': 'Género',
            'genero_otro': 'Especificá el género (si elegiste "Otro")',
            'formato': 'Formato del archivo',
            'archivo': 'Subir archivo',
            'imagen': 'Imagen de portada (opcional)',
        }
        widgets = {
            'genero': forms.Select(attrs={'id': 'id_genero', 'onchange': 'mostrarOtroGenero()'}),
            'genero_otro': forms.TextInput(attrs={
                'id': 'id_genero_otro',
                'placeholder': 'Escribí el género...',
                'style': 'display:none;'
            }),
            'formato': forms.Select(),
            'archivo': forms.ClearableFileInput(),
        }


class BuscarPost(forms.Form):
    titulo = forms.CharField(max_length=100)