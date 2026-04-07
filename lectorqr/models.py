from django.conf import settings
from django.db import models
from django.core.validators import RegexValidator
from .fields import EncryptedTextField

# =========================
# VALIDADOR ALFANUMÉRICO
# =========================
alphanumeric_10 = RegexValidator(
    regex=r'^[A-Za-z0-9]{1,10}$',
    message='El ID debe ser alfanumérico y tener máximo 10 caracteres.'
)


# =========================
# MODELO INVITADO
# =========================
class Invitado(models.Model):

    # 🔑 LLAVE PRIMARIA AUTOINCREMENTAL
    codigo = models.BigAutoField(
        primary_key=True,
        verbose_name="Código interno"
    )

    # 🆔 ID ALFANUMÉRICO (QR)
    id = models.CharField(
        max_length=10,
        unique=True,
        validators=[alphanumeric_10],
        verbose_name="ID QR"
    )

    # 🔐 CAMPOS CIFRADOS
    nombre = EncryptedTextField(verbose_name="Nombre")

    telefono = EncryptedTextField(
        verbose_name="Teléfono",
        null=True,
        blank=True
    )

    # 🏠 DIRECCIÓN (OPCIONAL Y CIFRADA)
    direccion = EncryptedTextField(
        verbose_name="Dirección",
        null=True,
        blank=True
    )

    autorizacion = EncryptedTextField(
        verbose_name="Autorización",
        default=""
    )

    # 📅 NUEVA FECHA DE INGRESO (editable)
    fecha_de_ingreso = models.DateField(
        verbose_name="Fecha de ingreso",
        null=True,
        blank=True
    )

    # 📅 FECHA DE REGISTRO AUTOMÁTICA
    fecha_de_registro = models.DateField(
        auto_now_add=True,
        verbose_name="Fecha de registro"
    )

    # 📷 IMAGEN (NO CIFRADA)
    foto_perfil = models.ImageField(
        upload_to='images/perfil/',
        null=True,
        blank=True
    )

    # 👤 REGISTRADO POR
    registrado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='invitados_registrados',
        verbose_name="Registrado por"
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.id} ({self.codigo})"

    class Meta:
        db_table = "pacientes"
        ordering = ["-codigo"]


# =========================
# REGISTRO DE ESCANEOS
# =========================
class ScanLog(models.Model):

    scanner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='scan_logs',
        verbose_name="Escaneado por"
    )

    invitado = models.ForeignKey(
        Invitado,
        on_delete=models.CASCADE,
        related_name='scan_logs',
        verbose_name="Invitado Escaneado"
    )

    timestamp = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha y Hora"
    )

    class Meta:
        verbose_name = "Registro de Escaneo"
        verbose_name_plural = "Registros de Escaneos"
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.scanner.username} escaneó a {self.invitado.id} el {self.timestamp}"