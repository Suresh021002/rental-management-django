from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Rule, Fees, Unit
from .serializers import RuleSerializer, FeesSerializer, UnitSerializer
from .services import validate_unit_pricing, ValidationError
import logging
logger = logging.getLogger('rental_app')

class RuleViewSet(viewsets.ModelViewSet):
    queryset = Rule.objects.all()
    serializer_class = RuleSerializer

class FeesViewSet(viewsets.ModelViewSet):
    queryset = Fees.objects.all()
    serializer_class = FeesSerializer

class UnitViewSet(viewsets.ModelViewSet):
    queryset = Unit.objects.all().select_related('rule','fees')
    serializer_class = UnitSerializer

    @action(detail=True, methods=['post'])
    def validate_pricing(self, request, pk=None):
        try:
            res = validate_unit_pricing(pk)
            return Response(res)
        except ValidationError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            logger.exception(e)
            return Response({'error':'Internal error'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

class HealthCheck(APIView):
    def get(self, request): return Response({'status':'ok'})
