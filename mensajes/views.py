from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Mensaje
from .forms import MensajeForm


@login_required
def bandeja_entrada(request):
    mensajes = Mensaje.objects.filter(destinatario=request.user)
    # Contar no leídos
    no_leidos = mensajes.filter(leido=False).count()
    return render(request, 'mensajes/bandeja.html', {
        'mensajes': mensajes,
        'no_leidos': no_leidos,
        'vista': 'entrada'
    })


@login_required
def mensajes_enviados(request):
    mensajes = Mensaje.objects.filter(remitente=request.user)
    return render(request, 'mensajes/bandeja.html', {
        'mensajes': mensajes,
        'vista': 'enviados'
    })


@login_required
def ver_mensaje(request, pk):
    mensaje = get_object_or_404(Mensaje, pk=pk)
    # Solo el remitente o destinatario pueden verlo
    if request.user != mensaje.remitente and request.user != mensaje.destinatario:
        return redirect('bandeja_entrada')
    # Marcar como leído si es el destinatario
    if request.user == mensaje.destinatario and not mensaje.leido:
        mensaje.leido = True
        mensaje.save()
    return render(request, 'mensajes/ver_mensaje.html', {'mensaje': mensaje})


@login_required
def enviar_mensaje(request):
    if request.method == 'POST':
        form = MensajeForm(request.POST)
        if form.is_valid():
            mensaje = form.save(commit=False)
            mensaje.remitente = request.user
            mensaje.save()
            return redirect('bandeja_entrada')
    else:
        # Si viene con ?para=username, preseleccionar destinatario
        destinatario_username = request.GET.get('para')
        initial = {}
        if destinatario_username:
            try:
                destinatario = User.objects.get(username=destinatario_username)
                initial['destinatario'] = destinatario
            except User.DoesNotExist:
                pass
        form = MensajeForm(initial=initial)
    return render(request, 'mensajes/enviar.html', {'form': form})


@login_required
def eliminar_mensaje(request, pk):
    mensaje = get_object_or_404(Mensaje, pk=pk)
    if request.user == mensaje.remitente or request.user == mensaje.destinatario:
        mensaje.delete()
    return redirect('bandeja_entrada')

def registro(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegistroForm()

    return render(request, "accounts/registro.html", {"form": form})