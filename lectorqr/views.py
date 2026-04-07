import io
import base64
import qrcode

from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy, reverse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import CreateView, TemplateView
from django.http import JsonResponse, HttpResponse
from django.contrib import messages

from . import models
from .models import Invitado
from .forms import InvitadoForm


# ======================================================
# REGISTRO DE RESULTADOS (SOLO STAFF Y SUPERUSERS)
# ======================================================
class InvitadoCreateView(LoginRequiredMixin, CreateView):
    model = Invitado
    form_class = InvitadoForm
    template_name = 'lectorqr/invitado_form.html'
    login_url = reverse_lazy('login')

    def form_valid(self, form):
        form.instance.registrado_por = self.request.user
        self.object = form.save()
        messages.success(
            self.request,
            "Resultados registrados exitosamente"
        )
        return redirect('invitado_qr_success', invitado_id=self.object.id)


# ======================================================
# PÁGINA DE ÉXITO CON QR (USUARIOS AUTENTICADOS)
# ======================================================
class InvitadoQRSuccessView(LoginRequiredMixin, TemplateView):
    template_name = 'lectorqr/invitado_qr_success.html'
    login_url = reverse_lazy('login')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        invitado_id = self.kwargs['invitado_id']
        invitado = get_object_or_404(Invitado, id=invitado_id)

        # Generar QR en memoria como base64 para mostrar inline
        qr_img = qrcode.make(invitado_id)
        buffer = io.BytesIO()
        qr_img.save(buffer, format='PNG')
        qr_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')

        context['invitado'] = invitado
        context['qr_base64'] = qr_base64
        context['download_url'] = reverse(
            'invitado_qr_download', kwargs={'invitado_id': invitado_id}
        )
        return context


# ======================================================
# DESCARGA DEL QR (USUARIOS AUTENTICADOS)
# ======================================================
def invitado_qr_download(request, invitado_id):
    if not request.user.is_authenticated:
        return redirect('login')

    get_object_or_404(Invitado, id=invitado_id)

    qr_img = qrcode.make(invitado_id)
    buffer = io.BytesIO()
    qr_img.save(buffer, format='PNG')
    buffer.seek(0)

    response = HttpResponse(buffer.getvalue(), content_type='image/png')
    response['Content-Disposition'] = f'attachment; filename="QR_{invitado_id}.png"'
    return response


# ======================================================
# PÁGINA DEL SCANNER (TODOS LOS USUARIOS AUTENTICADOS)
# ======================================================
class ScannerPageView(LoginRequiredMixin, TemplateView):
    template_name = "lectorqr/scanner.html"
    login_url = reverse_lazy('login')


# ======================================================
# CONSULTA POR QR (TODOS LOS USUARIOS AUTENTICADOS)
# ======================================================
def view_detalles_invitado(request):
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Acceso no autorizado'}, status=403)

    if request.method == 'POST':
        result_qr = request.POST.get('datoqr')

        try:
            invitadoBD = models.Invitado.objects.get(id=result_qr)
            
            # 📜 REGISTRAR EL ESCANEO
            models.ScanLog.objects.create(
                scanner=request.user,
                invitado=invitadoBD
            )
            
            return JsonResponse({'id_invitado': invitadoBD.id})

        except models.Invitado.DoesNotExist:
            return JsonResponse({'id_invitado': 0})

    return JsonResponse({'error': 'Solicitud no válida'}, status=400)


# ======================================================
# DETALLES DEL INVITADO (TODOS LOS USUARIOS AUTENTICADOS)
# ======================================================
def detalles_invitado(request):
    if not request.user.is_authenticated:
        return redirect('login')

    id_invitado = request.GET.get('id')

    if id_invitado:
        try:
            invitado = models.Invitado.objects.get(id=id_invitado)
            return render(
                request,
                "lectorqr/detalles_busqueda.html",
                {"invitado": invitado}
            )

        except models.Invitado.DoesNotExist:
            return render(
                request,
                "error.html",
                {
                    "error_message": (
                        f"No existe ningún registro para el ID de invitado: {id_invitado}"
                    )
                }
            )

    return JsonResponse(
        {"error": "No se proporcionó el parámetro 'id' en la URL."},
        status=400
    )
