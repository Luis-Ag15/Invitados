from django import forms
from .models import Invitado


class InvitadoForm(forms.ModelForm):

    foto_perfil = forms.ImageField(
        required=True,
        widget=forms.ClearableFileInput(attrs={
            'class': 'form-control'
        })
    )

    # 📅 FECHA CON CALENDARIO NATIVO DEL NAVEGADOR
    fecha_de_ingreso = forms.DateField(
        required=False,
        widget=forms.DateInput(
            attrs={
                'class': 'form-control',
                'type': 'date'  # 👈 ACTIVA EL CALENDARIO
            }
        )
    )

    # 🏠 DIRECCIÓN OPCIONAL
    direccion = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 2,
            'placeholder': 'Dirección (opcional)'
        })
    )

    class Meta:
        model = Invitado
        fields = [
            'id',
            'nombre',
            'telefono',
            'fecha_de_ingreso',
            'direccion',  # 👈 NUEVO CAMPO
            'autorizacion',
            'foto_perfil',
        ]

        widgets = {
            'id': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Código alfanumérico'
            }),
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre'
            }),
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '55-2478-5578'
            }),
            'autorizacion': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Autorización...'
            }),
        }