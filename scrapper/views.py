from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import DolarData
from .serializers import DolarDataSerializer

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_latest_dolar(request):
    """
    Endpoint para obtener el último valor del dólar almacenado
    Requiere autenticación por token
    """
    try:
        # Obtener el último registro
        latest_dolar = DolarData.objects.latest('date_scraped')
        serializer = DolarDataSerializer(latest_dolar)
        return Response(serializer.data)
    except DolarData.DoesNotExist:
        return Response(
            {"error": "No hay datos disponibles"}, 
            status=status.HTTP_404_NOT_FOUND
        )