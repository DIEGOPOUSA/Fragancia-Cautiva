

from rest_framework import serializers
from core.models import Categoria, Producto


# ── Serializer de Categoría ──────────────────────────────────────
class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre', 'descripcion', 'activa']


# ── Serializer de Producto ───────────────────────────────────────
class ProductoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'inspiracion', 'categoria', 'precio',
                  'stock', 'marca', 'familia_olfativa', 'tamanos',
                  'descripcion', 'activo']
