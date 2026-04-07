from django import forms
from django.contrib.auth.models import User
from .models import ChatRoom


class CreateRoomForm(forms.Form):
    name = forms.CharField(
        max_length=128,
        label='Nombre de la sala',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ej: Grupo de amigos',
        })
    )
    participants = forms.ModelMultipleChoiceField(
        queryset=User.objects.all(),
        label='Participantes',
        widget=forms.SelectMultiple(attrs={
            'class': 'form-control',
            'size': '8',
        }),
        help_text='Mantén presionado Ctrl para seleccionar varios usuarios.'
    )

    def __init__(self, *args, current_user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if current_user:
            # Excluir al usuario actual de la lista de participantes
            self.fields['participants'].queryset = User.objects.exclude(
                id=current_user.id
            ).order_by('username')
