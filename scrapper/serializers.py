from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from .models import DolarData

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_latest_dolar(request):
    try:
        latest_dolar = DolarData.objects.latest('date_scraped')
        data = {
            'value': str(latest_dolar.value),
            'date_scraped': latest_dolar.date_scraped
        }
        return Response(data)
    except DolarData.DoesNotExist:
        return Response(
            {"error": "No hay datos disponibles"}, 
            status=status.HTTP_404_NOT_FOUND
        )
    
from rest_framework import serializers
from .models import DolarData

class DolarDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = DolarData
        fields = ['value', 'date_scraped']