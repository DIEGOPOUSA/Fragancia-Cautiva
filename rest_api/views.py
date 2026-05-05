

from django.shortcuts import render
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.response import Response
from rest_framework.parsers import JSONParser
from django.views.decorators.csrf import csrf_exempt
from .serializers import CategoriaSerializer, ProductoSerializer
from core.models import Categoria, Producto

from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated


##################################################CATEGORÍAS##################################################

@csrf_exempt
@api_view(['GET', 'POST'])
@authentication_classes([TokenAuthentication])
@permission_classes((IsAuthenticated,))
def lista_categorias(request):
    """
    GET  /api/lista_categorias/   → Devuelve todas las categorías en JSON.
    POST /api/lista_categorias/   → Crea una categoría nueva.
    """
    if request.method == 'GET':
        categorias = Categoria.objects.all()
        serializer = CategoriaSerializer(categorias, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        data2 = JSONParser().parse(request)
        serializer = CategoriaSerializer(data=data2)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'POST'])
@authentication_classes([TokenAuthentication])
@permission_classes((IsAuthenticated,))
def agregarC(request):
    """POST /api/agregarC/ → Crea una categoría nueva."""
    if request.method == 'POST':
        data2 = JSONParser().parse(request)
        serializer = CategoriaSerializer(data=data2)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@authentication_classes([TokenAuthentication])
@permission_classes((IsAuthenticated,))
def controlC(request, idcategoria):
    """
    GET    /api/controlC/1  → Obtener categoría con id=1.
    PUT    /api/controlC/1  → Modificar categoría con id=1.
    DELETE /api/controlC/1  → Eliminar categoría con id=1.
    """
    try:
        categoria = Categoria.objects.get(id=idcategoria)
    except Categoria.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = CategoriaSerializer(categoria)
        return Response(serializer.data)

    elif request.method == 'PUT':
        data2 = JSONParser().parse(request)
        serializer = CategoriaSerializer(categoria, data=data2)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        categoria.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


##################################################PRODUCTOS##################################################

@api_view(['GET', 'POST'])
@authentication_classes([TokenAuthentication])
@permission_classes((IsAuthenticated,))
def lista_productos(request):
    """
    GET  /api/lista_productos/   → Devuelve todos los productos activos.
    POST /api/lista_productos/   → Crea un producto nuevo.
    """
    if request.method == 'GET':
        productos = Producto.objects.filter(activo=True)
        serializer = ProductoSerializer(productos, many=True)
        return Response(serializer.data)
    elif request.method == 'POST':
        data2 = JSONParser().parse(request)
        serializer = ProductoSerializer(data=data2)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'POST'])
@authentication_classes([TokenAuthentication])
@permission_classes((IsAuthenticated,))
def agregarP(request):
    """POST /api/agregarP/ → Crea un producto nuevo."""
    if request.method == 'POST':
        data2 = JSONParser().parse(request)
        serializer = ProductoSerializer(data=data2)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
@authentication_classes([TokenAuthentication])
@permission_classes((IsAuthenticated,))
def controlP(request, idproductos):
    """
    GET    /api/controlP/1  → Obtener producto con id=1.
    PUT    /api/controlP/1  → Modificar producto con id=1.
    DELETE /api/controlP/1  → Eliminar producto con id=1.
    """
    try:
        productos = Producto.objects.get(id=idproductos)
    except Producto.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = ProductoSerializer(productos)
        return Response(serializer.data)

    elif request.method == 'PUT':
        data2 = JSONParser().parse(request)
        serializer = ProductoSerializer(productos, data=data2)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    elif request.method == 'DELETE':
        productos.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
