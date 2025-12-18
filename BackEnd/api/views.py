from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from productos.models import Producto
from .serializers import ProductoSerializer
import random

@api_view(['GET'])
def getProductoAleatorio(request):
    pks = Producto.objects.values_list('pk', flat=True)
    if not pks:
        return Response({"error": "No hay personas"}, status=404)
    random_pk = random.choice(pks)
    productos = Producto.objects.get(pk=random_pk)
    serializer = ProductoSerializer(productos)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_productos(request):
    productos = Producto.objects.all()
    serializer = ProductoSerializer(productos, many=True)
    return Response(serializer.data)