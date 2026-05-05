from django.db import models
from django.contrib.auth.models import User



# 1) PERFIL DE USUARIO
# ═══════════════════════════════════════════════════════════════════════════
ROL_CHOICES = [
    ("cliente", "Cliente"),
    ("administrador", "Administrador"),
]


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    rol = models.CharField(max_length=15, choices=ROL_CHOICES, default="cliente")
    direccion = models.CharField(max_length=255, blank=True, null=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)
    imagen = models.ImageField(upload_to="perfiles/", blank=True, null=True)

    class Meta:
        db_table = "USER_PROFILE"
        verbose_name = "Perfil de usuario"
        verbose_name_plural = "Perfiles de usuarios"

    def __str__(self):
        return f"{self.user.username} ({self.get_rol_display()})"

    def es_admin(self):
        return self.rol == "administrador"



# 2) CATEGORÍA DE PRODUCTO
# ═══════════════════════════════════════════════════════════════════════════
class Categoria(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(blank=True, null=True)
    activa = models.BooleanField(default=True)

    class Meta:
        db_table = "CATEGORIA"
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"

    def __str__(self):
        return self.nombre



# 3) PRODUCTO (PERFUME)
# ═══════════════════════════════════════════════════════════════════════════
class Producto(models.Model):
    nombre = models.CharField(max_length=120)
    inspiracion = models.CharField(max_length=200, blank=True, null=True, verbose_name="Inspirado en")
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name="productos")
    precio = models.IntegerField(verbose_name="Precio (CLP)")
    stock = models.IntegerField(default=0)
    marca = models.CharField(max_length=80, blank=True, null=True)
    familia_olfativa = models.CharField(max_length=100, blank=True, null=True)
    tamanos = models.CharField(max_length=100, blank=True, null=True, verbose_name="Tamaños disponibles")
    descripcion = models.TextField(blank=True, null=True)
    imagen = models.ImageField(upload_to="productos/", blank=True, null=True)
    activo = models.BooleanField(default=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "PRODUCTO"
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ["-fecha_creacion"]

    def __str__(self):
        return f"{self.nombre} – {self.categoria.nombre}"



# 4) CARRITO DE COMPRAS (por usuario)
# ═══════════════════════════════════════════════════════════════════════════
class Carrito(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="carrito_items")
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)
    fecha_agregado = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "CARRITO"
        verbose_name = "Ítem de carrito"
        verbose_name_plural = "Carrito de compras"
        unique_together = ("usuario", "producto")  # Un producto por fila, se suma cantidad

    def subtotal(self):
        return self.producto.precio * self.cantidad

    def __str__(self):
        return f"{self.usuario.username} → {self.producto.nombre} x{self.cantidad}"



# 5) PEDIDO (orden de compra confirmada)
# ═══════════════════════════════════════════════════════════════════════════
ESTADO_PEDIDO = [
    ("pendiente", "Pendiente"),
    ("pagado", "Pagado"),
    ("preparacion", "En preparación"),
    ("despachado", "Despachado"),
    ("entregado", "Entregado"),
    ("cancelado", "Cancelado"),
]

METODO_PAGO = [
    ("credito", "Tarjeta de crédito"),
    ("debito", "Tarjeta de débito"),
    ("transferencia", "Transferencia bancaria"),
]


class Pedido(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name="pedidos")
    fecha = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=15, choices=ESTADO_PEDIDO, default="pagado")
    metodo_pago = models.CharField(max_length=15, choices=METODO_PAGO, default="credito")
    direccion_despacho = models.CharField(max_length=255)
    telefono = models.CharField(max_length=20, blank=True, null=True)
    total = models.IntegerField(default=0)

    class Meta:
        db_table = "PEDIDO"
        verbose_name = "Pedido"
        verbose_name_plural = "Pedidos"
        ordering = ["-fecha"]

    def __str__(self):
        return f"Pedido #{self.pk} – {self.usuario.username} – {self.get_estado_display()}"



# 6) DETALLE DE PEDIDO (líneas de cada orden)
# ═══════════════════════════════════════════════════════════════════════════
class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE, related_name="detalles")
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.PositiveIntegerField()
    precio_unitario = models.IntegerField()  # Precio al momento de la compra

    class Meta:
        db_table = "DETALLE_PEDIDO"
        verbose_name = "Detalle de pedido"
        verbose_name_plural = "Detalles de pedidos"

    def subtotal(self):
        return self.precio_unitario * self.cantidad

    def __str__(self):
        return f"{self.producto.nombre} x{self.cantidad} (Pedido #{self.pedido.pk})"
