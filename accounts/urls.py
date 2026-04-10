from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView, PasswordChangeDoneView
from .views import registro, perfil, editar_perfil

urlpatterns = [
    path('registro/', registro, name='registro'),
    path('login/', LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', LogoutView.as_view(next_page='inicio'), name='logout'),
    path('perfil/', perfil, name='perfil'),
    path('editar-perfil/', editar_perfil, name='editar_perfil'),
    path('cambiar-password/', PasswordChangeView.as_view(
        template_name='accounts/cambiar_password.html',
        success_url='/accounts/password-cambiado/'
    ), name='cambiar_password'),
    path('password-cambiado/', PasswordChangeDoneView.as_view(
        template_name='accounts/password_cambiado.html'
    ), name='password_cambiado'),
]
