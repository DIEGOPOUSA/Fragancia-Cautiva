from datetime import date

from django.contrib.auth.models import User
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Carrito, Categoria, Pedido, Producto, UserProfile


class RegistroTests(TestCase):
    def test_registro_publico_asigna_rol_cliente(self):
        response = self.client.post(
            reverse("core:registro"),
            {
                "nombre_completo": "Usuario Cliente",
                "username": "cliente1",
                "email": "cliente1@example.com",
                "fecha_nacimiento": "2000-01-01",
                "password": "ClaveSegura1!",
                "confirm_password": "ClaveSegura1!",
                "direccion": "Av. Siempre Viva 123",
                "rol": "administrador",
            },
            follow=True,
        )
        self.assertRedirects(response, reverse("core:login"))
        user = User.objects.get(username="cliente1")
        self.assertEqual(user.profile.rol, "cliente")

    def test_registro_rechaza_menor_de_edad(self):
        response = self.client.post(
            reverse("core:registro"),
            {
                "nombre_completo": "Usuario Menor",
                "username": "menor1",
                "email": "menor1@example.com",
                "fecha_nacimiento": str(date.today()),
                "password": "ClaveSegura1!",
                "confirm_password": "ClaveSegura1!",
            },
        )
        self.assertContains(response, "Debes tener al menos 13 años", status_code=200)


class SeguridadTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="cliente", email="cliente@test.com", password="ClaveSegura1!")
        UserProfile.objects.create(user=self.user, rol="cliente")

    def test_cliente_no_puede_entrar_al_panel_admin(self):
        self.client.login(username="cliente", password="ClaveSegura1!")
        response = self.client.get(reverse("core:admin_dashboard"), follow=True)
        self.assertRedirects(response, reverse("core:index"))
        messages = list(response.context["messages"])
        self.assertTrue(any("No tienes permisos de administrador" in str(msg) for msg in messages))


class PasswordResetTests(TestCase):
    @override_settings(EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend")
    def test_password_reset_envia_correo(self):
        User.objects.create_user(username="correo", email="correo@test.com", password="ClaveSegura1!")
        response = self.client.post(reverse("core:recuperar"), {"email": "correo@test.com"}, follow=True)
        self.assertRedirects(response, reverse("core:password_reset_done"))
        self.assertEqual(len(mail.outbox), 1)
        self.assertIn("Recuperación de contraseña", mail.outbox[0].subject)


class CheckoutTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="comprador", email="comprador@test.com", password="ClaveSegura1!")
        UserProfile.objects.create(user=self.user, rol="cliente")
        self.categoria = Categoria.objects.create(nombre="Mujer", activa=True)
        self.producto = Producto.objects.create(
            nombre="Perfume Test",
            categoria=self.categoria,
            precio=10000,
            stock=1,
            activo=True,
        )

    def test_checkout_rechaza_stock_insuficiente(self):
        Carrito.objects.create(usuario=self.user, producto=self.producto, cantidad=2)
        self.client.login(username="comprador", password="ClaveSegura1!")
        response = self.client.post(
            reverse("core:checkout"),
            {
                "nombre": "Comprador Final",
                "telefono": "+56912345678",
                "direccion": "Calle Larga 1234",
                "metodo_pago": "credito",
            },
            follow=True,
        )
        self.assertRedirects(response, reverse("core:carrito"))
        self.producto.refresh_from_db()
        self.assertEqual(self.producto.stock, 1)
        self.assertEqual(Pedido.objects.count(), 0)
        messages = list(response.context["messages"])
        self.assertTrue(any("Stock insuficiente" in str(msg) for msg in messages))
