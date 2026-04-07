from django import forms


class DeleteAccountForm(forms.Form):
    """
    Formulario para confirmar la eliminación de cuenta.
    Requiere la contraseña actual del usuario.
    """
    password = forms.CharField(
        label="Contraseña",
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ingresa tu contraseña para confirmar',
        }),
    )

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user')
        super().__init__(*args, **kwargs)

    def clean_password(self):
        password = self.cleaned_data.get('password')

        if not self.user.check_password(password):
            raise forms.ValidationError(
                "La contraseña ingresada no es correcta."
            )

        return password
