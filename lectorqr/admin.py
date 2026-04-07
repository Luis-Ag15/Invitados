from django.contrib import admin
from .models import Invitado, ScanLog

@admin.register(Invitado)
class InvitadoAdmin(admin.ModelAdmin):
    readonly_fields = ('registrado_por',)
    list_display = ('id', 'nombre', 'fecha_de_registro', 'registrado_por')
    search_fields = ('id', 'nombre', 'registrado_por__username')

@admin.register(ScanLog)
class ScanLogAdmin(admin.ModelAdmin):
    list_display = ('scanner', 'invitado', 'timestamp')
    list_filter = ('timestamp', 'scanner')
    search_fields = ('scanner__username', 'invitado__id', 'invitado__nombre')
