from django.shortcuts import render, redirect
from .models import Post, Autor, GeneroLiterario
from .forms import AutorForm, PostForm
from django.views.generic import ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.urls import reverse_lazy


def inicio(request):
    return render(request, 'blog/home.html')


def acerca_de(request):
    return render(request, 'blog/acerca_de.html')


def crear_autor(request):
    if request.method == "POST":
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('inicio')
    else:
        form = AutorForm()
    return render(request, 'blog/form_autor.html', {'form': form})


def buscar_post(request):
    resultados = []
    query = request.GET.get('query')
    if query:
        resultados = Post.objects.filter(titulo__icontains=query)
    return render(request, 'blog/buscar.html', {'resultados': resultados, 'query': query})


def lista_autores(request):
    autores = Autor.objects.all()
    return render(request, 'blog/autores.html', {'autores': autores})


def lista_generos(request):
    generos = GeneroLiterario.objects.all()
    return render(request, 'blog/generos.html', {'generos': generos})


class ListaPosts(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"


class DetallePost(DetailView):
    model = Post
    template_name = 'blog/detalle_post.html'


@login_required
def crear_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('lista_posts')
    else:
        form = PostForm()
    return render(request, 'blog/form_post.html', {'form': form, 'accion': 'Crear'})


class EditarPost(LoginRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/form_post.html'
    success_url = reverse_lazy('lista_posts')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['accion'] = 'Editar'
        return ctx


class BorrarPost(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'blog/confirmacion.html'
    success_url = reverse_lazy('lista_posts')