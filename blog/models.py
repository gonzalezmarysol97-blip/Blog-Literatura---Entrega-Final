from django.db import models
from ckeditor.fields import RichTextField


# AUTOR
class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=100)
    biografia = models.TextField(blank=True)
    obras_destacadas = models.CharField(max_length=300, blank=True)

    def __str__(self):
        return self.nombre


# GENERO LITERARIO
class GeneroLiterario(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    emoji = models.CharField(max_length=10, blank=True)

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Género Literario"
        verbose_name_plural = "Géneros Literarios"


# MODELO PRINCIPAL (POST)
class Post(models.Model):

    GENERO_CHOICES = [
        ('ficcion', 'Ficción'),
        ('comedia', 'Comedia'),
        ('romance', 'Romance'),
        ('terror', 'Terror'),
        ('historias', 'Historias'),
        ('otro', 'Otro'),
    ]

    FORMATO_CHOICES = [
        ('pdf', 'PDF'),
        ('word', 'Word'),
        ('txt', 'TXT'),
        ('otro', 'Otro'),
    ]

    titulo = models.CharField(max_length=100)
    subtitulo = models.CharField(max_length=100)
    contenido = RichTextField()
    imagen = models.ImageField(upload_to='posts/', null=True, blank=True)
    fecha = models.DateField(auto_now_add=True)

    genero = models.CharField(max_length=20, choices=GENERO_CHOICES, default='ficcion')
    genero_otro = models.CharField(max_length=100, blank=True, null=True, verbose_name='Especificá el género')
    formato = models.CharField(max_length=10, choices=FORMATO_CHOICES, default='pdf')
    archivo = models.FileField(upload_to='archivos/', null=True, blank=True)

    def __str__(self):
        return self.titulo