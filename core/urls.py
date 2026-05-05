from django.contrib.auth import views as auth_views
from django.urls import path, reverse_lazy

from . import views

app_name = "core"

urlpatterns = [
    path("", views.index, name="index"),
    path("catalogo/", views.catalogo, name="catalogo"),
    path("producto/<int:pk>/", views.producto_detalle, name="producto"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("registro/", views.registro_view, name="registro"),
    path(
        "recuperar/",
        auth_views.PasswordResetView.as_view(
            template_name="core/password_reset_form.html",
            email_template_name="core/password_reset_email.txt",
            subject_template_name="core/password_reset_subject.txt",
            success_url=reverse_lazy("core:password_reset_done"),
        ),
        name="recuperar",
    ),
    path(
        "recuperar/enviado/",
        auth_views.PasswordResetDoneView.as_view(template_name="core/password_reset_done.html"),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="core/password_reset_confirm.html",
            success_url=reverse_lazy("core:password_reset_complete"),
        ),
        name="password_reset_confirm",
    ),
    path(
        "reset/completo/",
        auth_views.PasswordResetCompleteView.as_view(template_name="core/password_reset_complete.html"),
        name="password_reset_complete",
    ),
    path("perfil/", views.perfil, name="perfil"),
    path("carrito/", views.carrito_view, name="carrito"),
    path("carrito/agregar/<int:producto_id>/", views.carrito_agregar, name="carrito_agregar"),
    path("carrito/actualizar/<int:item_id>/<str:accion>/", views.carrito_actualizar, name="carrito_actualizar"),
    path("carrito/vaciar/", views.carrito_vaciar, name="carrito_vaciar"),
    path("checkout/", views.checkout, name="checkout"),
    path("checkout-exito/<int:pedido_id>/", views.checkout_exito, name="checkout_exito"),
    path("compras/", views.compras, name="compras"),
    path("admin-panel/", views.admin_dashboard, name="admin_dashboard"),
    path("admin-panel/productos/", views.admin_productos, name="admin_productos"),
    path("admin-panel/productos/crear/", views.admin_producto_crear, name="admin_producto_crear"),
    path("admin-panel/productos/editar/<int:pk>/", views.admin_producto_editar, name="admin_producto_editar"),
    path("admin-panel/productos/eliminar/<int:pk>/", views.admin_producto_eliminar, name="admin_producto_eliminar"),
    path("admin-panel/inventario/", views.admin_inventario, name="admin_inventario"),
    path("admin-panel/pedidos/", views.admin_pedidos, name="admin_pedidos"),
    path("admin-panel/pedidos/<int:pk>/estado/<str:nuevo_estado>/", views.admin_pedido_estado, name="admin_pedido_estado"),
    path("admin-panel/usuarios/", views.admin_usuarios, name="admin_usuarios"),
    path("consumo-api/", views.consumo_api, name="consumo_api"),

]
