
from django.urls import path
from rest_api.views import (
    lista_categorias, agregarC, controlC,
    lista_productos, agregarP, controlP,
)
from rest_api.viewsLogin import login

urlpatterns = [
    # Categorías
    path('lista_categorias/', lista_categorias, name="lista_categorias"),
    path('agregarC/', agregarC, name="agregarC"),
    path('controlC/<idcategoria>', controlC, name="controlC"),
    # Productos
    path('lista_productos/', lista_productos, name="lista_productos"),
    path('agregarP/', agregarP, name="agregarP"),
    path('controlP/<idproductos>', controlP, name="controlP"),
    # Login (genera token)
    path('login/', login, name="login"),
]
