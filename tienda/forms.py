from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm

# 1. Formulario de LOGIN con estética SOZA
class LoginFormSOZA(AuthenticationForm):
    username = forms.CharField(label="", widget=forms.TextInput(attrs={
        'class': 'w-full bg-transparent border-b border-white/20 py-3 text-white focus:border-[#d4af37] focus:outline-none uppercase text-sm tracking-widest placeholder-white/30',
        'placeholder': 'USUARIO'
    }))
    password = forms.CharField(label="", widget=forms.PasswordInput(attrs={
        'class': 'w-full bg-transparent border-b border-white/20 py-3 text-white focus:border-[#d4af37] focus:outline-none uppercase text-sm tracking-widest placeholder-white/30',
        'placeholder': 'CONTRASEÑA'
    }))

# 2. Formulario de REGISTRO con estética SOZA
class RegistroFormSOZA(UserCreationForm):
    # Heredamos de UserCreationForm que ya trae los campos de usuario y contraseña
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Aplicamos el estilo minimalista de SOZA a todos los campos
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'w-full bg-transparent border-b border-white/20 py-3 text-white focus:border-[#d4af37] focus:outline-none uppercase text-sm tracking-widest placeholder-white/30',
                'placeholder': field.label.upper()
            })