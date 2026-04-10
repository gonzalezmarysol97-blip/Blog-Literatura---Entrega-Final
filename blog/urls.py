from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('acerca-de/', views.acerca_de, name='acerca_de'),
    path('autor/', views.crear_autor, name='crear_autor'),
    path('buscar/', views.buscar_post, name='buscar_post'),
    path('autores/', views.lista_autores, name='lista_autores'),
    path('libros/', views.lista_generos, name='lista_generos'),
    path('pages/', views.ListaPosts.as_view(), name='lista_posts'),
    path('pages/<int:pk>/', views.DetallePost.as_view(), name='detalle_post'),
    path('pages/crear/', views.crear_post, name='crear_post'),
    path('pages/editar/<int:pk>/', views.EditarPost.as_view(), name='editar_post'),
    path('pages/borrar/<int:pk>/', views.BorrarPost.as_view(), name='borrar_post'),
]