from django.contrib.auth import authenticate
from rest_framework.decorators import api_view, permission_classes, authentication_classes
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from rest_framework.permissions import AllowAny

@api_view(['POST'])
@authentication_classes([])       # No requiere autenticación previa
@permission_classes([AllowAny])   # Cualquiera puede pedir un token (es el login)
def login(request):

    username = request.data.get('username')
    password = request.data.get('password')

    if not username or not password:
        return Response("Debes enviar usuario y contraseña")

    user = authenticate(username=username, password=password)

    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        return Response(token.key)
    else:
        return Response("Credenciales inválidas")
    





