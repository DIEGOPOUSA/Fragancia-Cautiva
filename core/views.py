from functools import wraps

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db import transaction
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.http import url_has_allowed_host_and_scheme

from .forms import CheckoutForm, LoginForm, PerfilForm, ProductoForm, RegistroForm
from .models import Carrito, Categoria, DetallePedido, Pedido, Producto, UserProfile


def _get_profile(user):
    profile, _ = UserProfile.objects.get_or_create(user=user)
    return profile


def _admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, "Debes iniciar sesión para acceder.")
            return redirect(f"{reverse('core:login')}?next={request.path}")
        profile = _get_profile(request.user)
        if not profile.es_admin():
            messages.error(request, "No tienes permisos de administrador.")
            return redirect("core:index")
        return view_func(request, *args, **kwargs)

    return wrapper


def _cart_count(user):
    if user.is_authenticated:
        return Carrito.objects.filter(usuario=user).aggregate(total=Sum("cantidad"))["total"] or 0
    return 0


def _ensure_base_categories():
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


def _safe_redirect(request, fallback_name):
    candidate = request.POST.get("next") or request.GET.get("next") or request.META.get("HTTP_REFERER")
    if candidate and url_has_allowed_host_and_scheme(candidate, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
        return redirect(candidate)
    return redirect(fallback_name)


# Públicas

def index(request):
    _ensure_base_categories()
    productos_dest = Producto.objects.filter(activo=True)[:8]
    categorias = Categoria.objects.filter(activa=True)
    return render(
        request,
        "core/index.html",
        {
            "titulo": "Inicio",
            "productos": productos_dest,
            "categorias": categorias,
            "cart_count": _cart_count(request.user),
        },
    )


def catalogo(request):
    _ensure_base_categories()
    cat_activa = request.GET.get("cat", "Todos")
    categorias = Categoria.objects.filter(activa=True)
    productos = Producto.objects.filter(activo=True)
    if cat_activa != "Todos":
        productos = productos.filter(categoria__nombre=cat_activa)
    return render(
        request,
        "core/catalogo.html",
        {
            "titulo": "Catálogo",
            "productos": productos,
            "categorias": categorias,
            "categoria_activa": cat_activa,
            "cart_count": _cart_count(request.user),
        },
    )


def producto_detalle(request, pk):
    prod = get_object_or_404(Producto, pk=pk, activo=True)
    relacionados = Producto.objects.filter(categoria=prod.categoria, activo=True).exclude(pk=pk)[:4]
    return render(
        request,
        "core/producto.html",
        {
            "titulo": prod.nombre,
            "producto": prod,
            "relacionados": relacionados,
            "cart_count": _cart_count(request.user),
        },
    )


# Autenticación

def registro_view(request):
    if request.user.is_authenticated:
        return redirect("core:index")
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data["username"],
                email=form.cleaned_data["email"],
                password=form.cleaned_data["password"],
                first_name=form.cleaned_data["nombre_completo"],
            )
            UserProfile.objects.create(
                user=user,
                rol=form.cleaned_data["rol"],
                direccion=form.cleaned_data.get("direccion", ""),
                fecha_nacimiento=form.cleaned_data.get("fecha_nacimiento"),
            )
            messages.success(request, "Cuenta creada correctamente. Ya puedes iniciar sesión.")
            return redirect("core:login")
    else:
        form = RegistroForm()
    return render(request, "core/registro.html", {"titulo": "Crear cuenta", "form": form, "cart_count": 0})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("core:index")
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data["email"]
            password = form.cleaned_data["password"]
            user_obj = User.objects.filter(email=email).first()
            if user_obj is None:
                messages.error(request, "No existe una cuenta con ese correo.")
                return render(request, "core/login.html", {"titulo": "Iniciar sesión", "form": form, "cart_count": 0})
            user = authenticate(request, username=user_obj.username, password=password)
            if user is not None:
                login(request, user)
                profile = _get_profile(user)
                messages.success(request, f"Bienvenido/a, {user.first_name or user.username}.")
                next_url = request.POST.get("next")
                if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()):
                    return redirect(next_url)
                if profile.es_admin():
                    return redirect("core:admin_dashboard")
                return redirect("core:perfil")
            messages.error(request, "Contraseña incorrecta.")
    else:
        form = LoginForm()
    return render(request, "core/login.html", {"titulo": "Iniciar sesión", "form": form, "cart_count": 0, "next": request.GET.get("next", "")})


def logout_view(request):
    logout(request)
    messages.info(request, "Sesión cerrada correctamente.")
    return redirect("core:login")


# Cliente

@login_required(login_url="/login/")
def perfil(request):
    profile = _get_profile(request.user)
    if request.method == "POST":
        form = PerfilForm(request.POST, user=request.user)
        if form.is_valid():
            request.user.first_name = form.cleaned_data["nombre_completo"]
            request.user.username = form.cleaned_data["username"]
            request.user.email = form.cleaned_data["email"]
            request.user.save()
            profile.fecha_nacimiento = form.cleaned_data.get("fecha_nacimiento")
            profile.direccion = form.cleaned_data.get("direccion", "")
            profile.save()
            messages.success(request, "Perfil actualizado correctamente.")
            return redirect("core:perfil")
    else:
        form = PerfilForm(
            user=request.user,
            initial={
                "nombre_completo": request.user.first_name,
                "username": request.user.username,
                "email": request.user.email,
                "fecha_nacimiento": profile.fecha_nacimiento,
                "direccion": profile.direccion,
            },
        )
    return render(
        request,
        "core/perfil.html",
        {"titulo": "Mi perfil", "form": form, "profile": profile, "cart_count": _cart_count(request.user)},
    )


@login_required(login_url="/login/")
def carrito_view(request):
    items = Carrito.objects.filter(usuario=request.user).select_related("producto")
    subtotal = sum(item.subtotal() for item in items)
    despacho = 0 if subtotal > 50000 else 3990
    profile = _get_profile(request.user)
    checkout_form = CheckoutForm(
        initial={
            "nombre": request.user.first_name,
            "direccion": profile.direccion or "",
        }
    )
    return render(
        request,
        "core/carrito.html",
        {
            "titulo": "Carrito de compras",
            "items": items,
            "subtotal": subtotal,
            "despacho": despacho,
            "total": subtotal + despacho,
            "checkout_form": checkout_form,
            "cart_count": _cart_count(request.user),
        },
    )


@login_required(login_url="/login/")
def carrito_agregar(request, producto_id):
    prod = get_object_or_404(Producto, pk=producto_id, activo=True)
    if prod.stock <= 0:
        messages.error(request, f'"{prod.nombre}" no tiene stock disponible.')
        return _safe_redirect(request, "core:catalogo")

    item, created = Carrito.objects.get_or_create(usuario=request.user, producto=prod, defaults={"cantidad": 1})
    if not created:
        if item.cantidad >= prod.stock:
            messages.warning(request, f'Solo hay {prod.stock} unidades disponibles de "{prod.nombre}".')
            return _safe_redirect(request, "core:catalogo")
        item.cantidad += 1
        item.save()
    messages.success(request, f'"{prod.nombre}" fue añadido al carrito.')
    return _safe_redirect(request, "core:catalogo")


@login_required(login_url="/login/")
def carrito_actualizar(request, item_id, accion):
    item = get_object_or_404(Carrito, pk=item_id, usuario=request.user)
    if accion == "sumar":
        if item.cantidad >= item.producto.stock:
            messages.warning(request, f"No puedes superar el stock disponible ({item.producto.stock}).")
        else:
            item.cantidad += 1
            item.save()
    elif accion == "restar" and item.cantidad > 1:
        item.cantidad -= 1
        item.save()
    elif accion == "eliminar":
        item.delete()
    return redirect("core:carrito")


@login_required(login_url="/login/")
def carrito_vaciar(request):
    Carrito.objects.filter(usuario=request.user).delete()
    messages.info(request, "Carrito vaciado.")
    return redirect("core:carrito")


@login_required(login_url="/login/")
def checkout(request):
    if request.method != "POST":
        return redirect("core:carrito")

    items = Carrito.objects.filter(usuario=request.user).select_related("producto")
    if not items.exists():
        messages.warning(request, "Tu carrito está vacío.")
        return redirect("core:carrito")

    form = CheckoutForm(request.POST)
    if not form.is_valid():
        subtotal = sum(i.subtotal() for i in items)
        despacho = 0 if subtotal > 50000 else 3990
        return render(
            request,
            "core/carrito.html",
            {
                "titulo": "Carrito de compras",
                "items": items,
                "subtotal": subtotal,
                "despacho": despacho,
                "total": subtotal + despacho,
                "checkout_form": form,
                "cart_count": _cart_count(request.user),
            },
        )

    try:
        with transaction.atomic():
            items = list(
                Carrito.objects.select_for_update().filter(usuario=request.user).select_related("producto")
            )
            if not items:
                messages.warning(request, "Tu carrito está vacío.")
                return redirect("core:carrito")

            subtotal = sum(item.subtotal() for item in items)
            despacho = 0 if subtotal > 50000 else 3990
            total = subtotal + despacho

            for item in items:
                item.producto.refresh_from_db()
                if item.producto.stock < item.cantidad:
                    messages.error(
                        request,
                        f"Stock insuficiente para {item.producto.nombre}. Disponible: {item.producto.stock}.",
                    )
                    return redirect("core:carrito")

            pedido = Pedido.objects.create(
                usuario=request.user,
                estado="pagado",
                metodo_pago=form.cleaned_data["metodo_pago"],
                direccion_despacho=form.cleaned_data["direccion"],
                telefono=form.cleaned_data.get("telefono", ""),
                total=total,
            )

            for item in items:
                DetallePedido.objects.create(
                    pedido=pedido,
                    producto=item.producto,
                    cantidad=item.cantidad,
                    precio_unitario=item.producto.precio,
                )
                item.producto.stock -= item.cantidad
                item.producto.save(update_fields=["stock"])

            Carrito.objects.filter(usuario=request.user).delete()
    except Exception:
        messages.error(request, "Ocurrió un problema al procesar la compra. Intenta nuevamente.")
        return redirect("core:carrito")

    messages.success(request, "¡Pago realizado con éxito!")
    return redirect("core:checkout_exito", pedido_id=pedido.pk)


@login_required(login_url="/login/")
def checkout_exito(request, pedido_id):
    pedido = get_object_or_404(Pedido, pk=pedido_id, usuario=request.user)
    detalles = pedido.detalles.select_related("producto")
    return render(
        request,
        "core/checkout_exito.html",
        {"titulo": "Pago exitoso", "pedido": pedido, "detalles": detalles, "cart_count": 0},
    )


@login_required(login_url="/login/")
def compras(request):
    pedidos = Pedido.objects.filter(usuario=request.user).prefetch_related("detalles__producto")
    return render(
        request,
        "core/compras.html",
        {"titulo": "Mis compras", "pedidos": pedidos, "cart_count": _cart_count(request.user)},
    )


# Panel administrador

@_admin_required
def admin_dashboard(request):
    total_clientes = UserProfile.objects.filter(rol="cliente").count()
    total_productos = Producto.objects.filter(activo=True).count()
    total_pedidos = Pedido.objects.count()
    ingresos = Pedido.objects.aggregate(total=Sum("total"))["total"] or 0
    metricas = [
        {"titulo": "Ingresos totales", "valor": f"${ingresos:,}".replace(",", "."), "detalle": "Acumulado"},
        {"titulo": "Pedidos procesados", "valor": str(total_pedidos), "detalle": "Todas las órdenes"},
        {"titulo": "Clientes registrados", "valor": str(total_clientes), "detalle": "Dato real desde BD"},
        {"titulo": "Productos activos", "valor": str(total_productos), "detalle": "En catálogo"},
    ]
    return render(request, "core/admin_panel/dashboard.html", {"titulo": "Dashboard", "metricas": metricas})


@_admin_required
def admin_productos(request):
    productos = Producto.objects.select_related("categoria").all()
    return render(request, "core/admin_panel/productos.html", {"titulo": "Productos", "productos": productos})


@_admin_required
def admin_producto_crear(request):
    if request.method == "POST":
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Producto creado correctamente.")
            return redirect("core:admin_productos")
    else:
        form = ProductoForm()
    return render(
        request,
        "core/admin_panel/producto_form.html",
        {"titulo": "Agregar producto", "form": form, "accion": "Crear", "cart_count": _cart_count(request.user)},
    )


@_admin_required
def admin_producto_editar(request, pk):
    prod = get_object_or_404(Producto, pk=pk)
    if request.method == "POST":
        form = ProductoForm(request.POST, request.FILES, instance=prod)
        if form.is_valid():
            form.save()
            messages.success(request, "Producto actualizado correctamente.")
            return redirect("core:admin_productos")
    else:
        form = ProductoForm(instance=prod)
    return render(
        request,
        "core/admin_panel/producto_form.html",
        {"titulo": "Editar producto", "form": form, "accion": "Guardar cambios", "cart_count": _cart_count(request.user)},
    )


@_admin_required
def admin_producto_eliminar(request, pk):
    prod = get_object_or_404(Producto, pk=pk)
    nombre = prod.nombre
    prod.activo = False
    prod.save(update_fields=["activo"])
    messages.success(request, f'Producto "{nombre}" eliminado del catálogo.')
    return redirect("core:admin_productos")


@_admin_required
def admin_inventario(request):
    productos = Producto.objects.filter(activo=True).select_related("categoria")
    return render(
        request,
        "core/admin_panel/inventario.html",
        {"titulo": "Inventario", "productos": productos, "cart_count": _cart_count(request.user)},
    )


@_admin_required
def admin_pedidos(request):
    pedidos = Pedido.objects.select_related("usuario").prefetch_related("detalles__producto").all()
    return render(
        request,
        "core/admin_panel/pedidos.html",
        {"titulo": "Pedidos", "pedidos": pedidos, "cart_count": _cart_count(request.user)},
    )


@_admin_required
def admin_pedido_estado(request, pk, nuevo_estado):
    pedido = get_object_or_404(Pedido, pk=pk)
    estados_validos = {estado for estado, _ in Pedido._meta.get_field("estado").choices}
    if nuevo_estado not in estados_validos:
        messages.error(request, "El estado solicitado no es válido.")
        return redirect("core:admin_pedidos")
    pedido.estado = nuevo_estado
    pedido.save(update_fields=["estado"])
    messages.success(request, f"Pedido #{pk} actualizado a {pedido.get_estado_display()}.")
    return redirect("core:admin_pedidos")


@_admin_required
def admin_usuarios(request):
    perfiles = UserProfile.objects.select_related("user").all()
    return render(
        request,
        "core/admin_panel/usuarios.html",
        {"titulo": "Usuarios", "usuarios": perfiles, "cart_count": _cart_count(request.user)},
    )

def consumo_api(request):
    return render(request, "core/consumo_api.html", {
        "titulo": "Consumo de API",
        "cart_count": _cart_count(request.user),
    })