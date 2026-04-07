from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout
from django.contrib import messages

from .forms import DeleteAccountForm


@login_required
def delete_account(request):
    """
    Vista para eliminar la cuenta del usuario.
    - GET: muestra el formulario de confirmación.
    - POST: valida la contraseña y elimina la cuenta.
    """
    if request.method == 'POST':
        form = DeleteAccountForm(request.POST, user=request.user)

        if form.is_valid():
            user = request.user
            logout(request)
            user.delete()
            messages.success(
                request,
                "Tu cuenta ha sido eliminada correctamente."
            )
            return redirect('home')
    else:
        form = DeleteAccountForm(user=request.user)

    return render(request, 'delete/delete_confirm.html', {'form': form})
