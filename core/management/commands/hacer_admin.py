"""
Comando: python manage.py hacer_admin <username>

Convierte cualquier usuario existente en administrador de Fragancia Cautiva.
Si el usuario no tiene perfil (UserProfile), lo crea automáticamente.

Uso:
    python manage.py hacer_admin admin
    python manage.py hacer_admin maria01
"""

from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from core.models import UserProfile


class Command(BaseCommand):
    help = "Convierte un usuario en administrador de Fragancia Cautiva"

    def add_arguments(self, parser):
        parser.add_argument("username", type=str, help="Nombre de usuario a convertir")

    def handle(self, *args, **options):
        username = options["username"]

        try:
            user = User.objects.get(username=username)
        except User.DoesNotExist:
            self.stdout.write(self.style.ERROR(f'El usuario "{username}" no existe.'))
            self.stdout.write("Usuarios disponibles:")
            for u in User.objects.all():
                self.stdout.write(f"  - {u.username} ({u.email})")
            return

        profile, created = UserProfile.objects.get_or_create(user=user)
        profile.rol = "administrador"
        profile.save()

        if created:
            self.stdout.write(self.style.SUCCESS(
                f'Se creó el perfil y se asignó rol ADMINISTRADOR a "{username}".'
            ))
        else:
            self.stdout.write(self.style.SUCCESS(
                f'El usuario "{username}" ahora es ADMINISTRADOR.'
            ))
