"""Crea (o actualiza) el usuario administrador del equipo.

Uso:
    python manage.py crear_admin
    python manage.py crear_admin --usuario otro --password OtraClave123 --email equipo@correo.com
"""
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Crea el superusuario administrador del equipo EcoVerde RD.'

    def add_arguments(self, parser):
        parser.add_argument('--usuario', default='admin')
        parser.add_argument('--password', default='EcoVerde2026')
        parser.add_argument('--email', default='admin@ecoverde.do')

    def handle(self, *args, **opciones):
        User = get_user_model()
        usuario, creado = User.objects.get_or_create(username=opciones['usuario'])
        usuario.email = opciones['email']
        usuario.is_staff = True
        usuario.is_superuser = True
        usuario.set_password(opciones['password'])
        usuario.save()
        accion = 'creado' if creado else 'actualizado'
        self.stdout.write(self.style.SUCCESS(f'Administrador "{usuario.username}" {accion} correctamente.'))
