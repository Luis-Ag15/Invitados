from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('lectorqr', '0003_alter_invitado_registrado_por_alter_scanlog_invitado'),
    ]

    operations = [
        migrations.RenameField(
            model_name='invitado',
            old_name='resultado_prueba',
            new_name='autorizacion',
        ),
    ]
