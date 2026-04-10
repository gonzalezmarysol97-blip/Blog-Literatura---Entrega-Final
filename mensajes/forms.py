from django import forms
from django.contrib.auth.models import User
from .models import Mensaje
from django.contrib.auth.forms import UserCreationForm


class MensajeForm(forms.ModelForm):
    destinatario = forms.ModelChoiceField(
        queryset=User.objects.all(),
        label="Para",
        widget=forms.Select()
    )

    class Meta:
        model = Mensaje
        fields = ['destinatario', 'asunto', 'cuerpo']
        labels = {
            'asunto': 'Asunto',
            'cuerpo': 'Mensaje',
        }
        widgets = {
            'asunto': forms.TextInput(attrs={'placeholder': 'Asunto del mensaje...'}),
            'cuerpo': forms.Textarea(attrs={'placeholder': 'Escribí tu mensaje acá...', 'rows': 5}),
        }

class RegistroForm(UserCreationForm):
    email = forms.EmailField(label="Correo electrónico")

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Labels en español
        self.fields["username"].label = "Usuario"
        self.fields["password1"].label = "Contraseña"
        self.fields["password2"].label = "Confirmar contraseña"

        # 👇 HELP TEXT EN ESPAÑOL
        self.fields["username"].help_text = "Máximo 150 caracteres. Solo letras, números y @/./+/-/_"
        self.fields["email"].help_text = "Ingresá un correo electrónico válido"
        self.fields["password1"].help_text = "La contraseña debe tener al menos 8 caracteres"
        self.fields["password2"].help_text = "Repetí la contraseña para confirmar"