from datetime import date

from django import forms
from django.contrib.auth.models import User

from .models import Producto, Categoria

_input = {"class": "form-control"}
_select = {"class": "form-select"}


def _calcular_edad(fecha_nacimiento):
    if not fecha_nacimiento:
        return 0
    hoy = date.today()
    edad = hoy.year - fecha_nacimiento.year
    if (hoy.month, hoy.day) < (fecha_nacimiento.month, fecha_nacimiento.day):
        edad -= 1
    return edad


class RegistroForm(forms.Form):
    nombre_completo = forms.CharField(
        max_length=150,
        min_length=5,
        widget=forms.TextInput(attrs={**_input, "autocomplete": "name"}),
        label="Nombre completo",
    )
    username = forms.CharField(
        max_length=50,
        min_length=4,
        widget=forms.TextInput(attrs={**_input, "autocomplete": "username"}),
        label="Nombre de usuario",
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={**_input, "autocomplete": "email"}),
        label="Correo electrónico",
    )
    fecha_nacimiento = forms.DateField(
        input_formats=["%Y-%m-%d"],
        widget=forms.DateInput(format="%Y-%m-%d", attrs={**_input, "type": "date"}),
        label="Fecha de nacimiento",
    )
    password = forms.CharField(
        min_length=8,
        max_length=18,
        widget=forms.PasswordInput(attrs={**_input, "autocomplete": "new-password"}),
        label="Contraseña",
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={**_input, "autocomplete": "new-password"}),
        label="Repetir contraseña",
    )
    direccion = forms.CharField(
        required=False,
        max_length=255,
        widget=forms.TextInput(attrs={**_input, "placeholder": "Av. Ejemplo 1234"}),
        label="Dirección (opcional)",
    )

    def clean_username(self):
        username = self.cleaned_data["username"].strip()
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Este nombre de usuario ya está registrado.")
        return username

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Ya existe una cuenta con este correo.")
        return email

    def clean_fecha_nacimiento(self):
        fecha = self.cleaned_data["fecha_nacimiento"]
        if _calcular_edad(fecha) < 13:
            raise forms.ValidationError("Debes tener al menos 13 años para registrarte.")
        return fecha

    def clean(self):
        cleaned = super().clean()
        password = cleaned.get("password", "")
        confirm_password = cleaned.get("confirm_password", "")
        errores = []

        if len(password) < 8 or len(password) > 18:
            errores.append("Debe tener entre 8 y 18 caracteres.")
        if not any(c.isupper() for c in password):
            errores.append("Debe incluir al menos una mayúscula.")
        if not any(c.islower() for c in password):
            errores.append("Debe incluir al menos una minúscula.")
        if not any(c.isdigit() for c in password):
            errores.append("Debe incluir al menos un número.")
        if not any(not c.isalnum() for c in password):
            errores.append("Debe incluir al menos un carácter especial.")
        if errores:
            self.add_error("password", " ".join(errores))
        if password != confirm_password:
            self.add_error("confirm_password", "Las contraseñas no coinciden.")
        return cleaned


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={**_input, "placeholder": "correo@ejemplo.cl", "autocomplete": "email"}),
        label="Correo electrónico",
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={**_input, "placeholder": "••••••••", "autocomplete": "current-password"}),
        label="Contraseña",
    )


class PerfilForm(forms.Form):
    nombre_completo = forms.CharField(
        max_length=150,
        min_length=5,
        widget=forms.TextInput(attrs={**_input, "autocomplete": "name"}),
        label="Nombre completo",
    )
    username = forms.CharField(
        max_length=50,
        min_length=4,
        widget=forms.TextInput(attrs={**_input, "autocomplete": "username"}),
        label="Nombre de usuario",
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={**_input, "autocomplete": "email"}),
        label="Correo electrónico",
    )
    fecha_nacimiento = forms.DateField(
        required=False,
        input_formats=["%Y-%m-%d"],
        widget=forms.DateInput(format="%Y-%m-%d", attrs={**_input, "type": "date"}),
        label="Fecha de nacimiento",
    )
    direccion = forms.CharField(
        required=False,
        max_length=255,
        widget=forms.TextInput(attrs={**_input, "autocomplete": "street-address"}),
        label="Dirección de despacho",
    )

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.current_user = user

    def clean_username(self):
        username = self.cleaned_data["username"].strip()
        qs = User.objects.filter(username=username)
        if self.current_user:
            qs = qs.exclude(pk=self.current_user.pk)
        if qs.exists():
            raise forms.ValidationError("Este nombre de usuario ya está en uso.")
        return username

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        qs = User.objects.filter(email=email)
        if self.current_user:
            qs = qs.exclude(pk=self.current_user.pk)
        if qs.exists():
            raise forms.ValidationError("Ya existe otra cuenta con este correo.")
        return email

    def clean_fecha_nacimiento(self):
        fecha = self.cleaned_data.get("fecha_nacimiento")
        if fecha and _calcular_edad(fecha) < 13:
            raise forms.ValidationError("La fecha de nacimiento no es válida.")
        return fecha


class ProductoForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        categorias_base = [
            ("Hombre", "Perfiles aromáticos, marinos y amaderados."),
            ("Mujer", "Fragancias florales, gourmand y frutales."),
            ("Nicho", "Selección premium e inspiraciones exclusivas."),
        ]
        for nombre, descripcion in categorias_base:
            Categoria.objects.get_or_create(
                nombre=nombre,
                defaults={"descripcion": descripcion, "activa": True},
            )
        self.fields["categoria"].queryset = Categoria.objects.filter(activa=True).order_by("nombre")
        self.fields["categoria"].empty_label = "Selecciona una categoría"

    class Meta:
        model = Producto
        fields = [
            "nombre", "inspiracion", "categoria", "precio", "stock",
            "marca", "familia_olfativa", "tamanos", "descripcion", "imagen", "activo",
        ]
        widgets = {
            "nombre": forms.TextInput(attrs=_input),
            "inspiracion": forms.TextInput(attrs={**_input, "placeholder": "Ej: Inspirado en Cloud"}),
            "categoria": forms.Select(attrs=_select),
            "precio": forms.NumberInput(attrs={**_input, "min": "0"}),
            "stock": forms.NumberInput(attrs={**_input, "min": "0"}),
            "marca": forms.TextInput(attrs=_input),
            "familia_olfativa": forms.TextInput(attrs={**_input, "placeholder": "Ej: Dulce floral"}),
            "tamanos": forms.TextInput(attrs={**_input, "placeholder": "Ej: 35 ml / 100 ml"}),
            "descripcion": forms.Textarea(attrs={**_input, "rows": 3}),
            "imagen": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }


class CheckoutForm(forms.Form):
    nombre = forms.CharField(
        min_length=5,
        max_length=150,
        widget=forms.TextInput(attrs={**_input, "placeholder": "Ej: María González", "autocomplete": "name"}),
        label="Nombre completo",
    )
    telefono = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={**_input, "placeholder": "+56 9 1234 5678", "autocomplete": "tel"}),
        label="Teléfono",
    )
    direccion = forms.CharField(
        min_length=8,
        max_length=255,
        widget=forms.TextInput(attrs={**_input, "placeholder": "Av. Libertador 1234", "autocomplete": "street-address"}),
        label="Dirección de despacho",
    )
    metodo_pago = forms.ChoiceField(
        choices=[
            ("", "Selecciona un método"),
            ("credito", "Tarjeta de crédito"),
            ("debito", "Tarjeta de débito"),
            ("transferencia", "Transferencia bancaria"),
        ],
        widget=forms.Select(attrs=_select),
        label="Método de pago",
    )

    def clean_telefono(self):
        telefono = self.cleaned_data["telefono"].replace(" ", "")
        if not telefono:
            raise forms.ValidationError("Ingresa un teléfono de contacto.")
        return telefono
