from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('lectorqr', '0001_initial'),
    ]

    operations = [
        # 1. Renombrar el modelo Paciente → Invitado
        migrations.RenameModel(
            old_name='Paciente',
            new_name='Invitado',
        ),
        # 2. Renombrar el campo FK en ScanLog: paciente → invitado
        migrations.RenameField(
            model_name='scanlog',
            old_name='paciente',
            new_name='invitado',
        ),
    ]
