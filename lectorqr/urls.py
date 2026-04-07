from django.urls import path
from . import views
from .views import ScannerPageView, InvitadoCreateView, InvitadoQRSuccessView

urlpatterns = [

    path('scanner/', ScannerPageView.as_view(), name='scanner'),
    path('buscar-invitado/', views.view_detalles_invitado, name='view_detalles_invitado'),
    path('detalles-busqueda/', views.detalles_invitado, name='detalles_invitado'),
    path('visitantes/', InvitadoCreateView.as_view(), name='invitado_create'),
    path('resultados/<str:invitado_id>/qr/', InvitadoQRSuccessView.as_view(), name='invitado_qr_success'),
    path('resultados/<str:invitado_id>/qr/download/', views.invitado_qr_download, name='invitado_qr_download'),

]
