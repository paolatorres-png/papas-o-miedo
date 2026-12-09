import usuarios.models
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        (
            "usuarios",
            "0002_alter_rol_options_alter_usuario_options_alter_rol_id_and_more",
        ),
    ]

    operations = [
        migrations.AlterModelManagers(
            name="usuario",
            managers=[
                ("objects", usuarios.models.UsuarioManager()),
            ],
        ),
        migrations.RenameField(
            model_name="rol",
            old_name="id",
            new_name="id_rol",
        ),
        migrations.RenameField(
            model_name="usuario",
            old_name="id",
            new_name="idUsuario",
        ),
        migrations.RenameField(
            model_name="usuario",
            old_name="is_active",
            new_name="activo",
        ),
        migrations.RenameField(
            model_name="usuario",
            old_name="first_name",
            new_name="nombres",
        ),
        migrations.RenameField(
            model_name="usuario",
            old_name="last_name",
            new_name="apellidos",
        ),
        migrations.RenameField(
            model_name="usuario",
            old_name="username",
            new_name="nombreUsuario",
        ),
        migrations.RenameField(
            model_name="usuario",
            old_name="email",
            new_name="correo",
        ),
        migrations.RenameField(
            model_name="usuario",
            old_name="password",
            new_name="contrasenaHash",
        ),
        migrations.AlterField(
            model_name="usuario",
            name="tipo_identificacion",
            field=models.CharField(
                blank=True,
                choices=[
                    ("CC", "Cédula de ciudadanía"),
                    ("CE", "Cédula de extranjería"),
                    ("TI", "Tarjeta de identidad"),
                    ("PAS", "Pasaporte"),
                ],
                db_column="tipo_identificacion",
                max_length=3,
            ),
        ),
        migrations.RenameField(
            model_name="usuario",
            old_name="tipo_identificacion",
            new_name="tipoIdentificacion",
        ),
        migrations.AlterField(
            model_name="usuario",
            name="numero_identificacion",
            field=models.CharField(
                blank=True,
                db_column="numero_identificacion",
                max_length=20,
                null=True,
                unique=True,
            ),
        ),
        migrations.RenameField(
            model_name="usuario",
            old_name="numero_identificacion",
            new_name="numeroIdentificacion",
        ),
        migrations.RenameField(
            model_name="usuario",
            old_name="date_joined",
            new_name="fecha_creacion",
        ),
    ]
