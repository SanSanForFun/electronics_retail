from rest_framework import viewsets, permissions
from users.permissions import IsActiveUser
from rest_framework.decorators import action
from rest_framework.response import Response

from retail.models import NetworkNode
from retail.serializers import NetworkNodeSerializer


class NetworkNodeViewSet(viewsets.ModelViewSet):
    queryset = NetworkNode.objects.select_related('contact', 'supplier').prefetch_related('product')
    serializer_class = NetworkNodeSerializer
    permission_classes = [permissions.IsAuthenticated, IsActiveUser]

    def get_queryset(self):
        queryset = NetworkNode.objects.select_related('contact', 'supplier').prefetch_related('product').all()

        # Фильтрация по стране
        country = self.request.query_params.get('country')
        if country:
            queryset = queryset.filter(contact__country=country)

        return queryset

    @action(detail=True, methods=['post'])
    def clear_debt(self, request, pk=None):
        """Очистить задолженность"""
        network_node = self.get_object()
        old_debt = network_node.debt
        network_node.debt = 0
        network_node.save()
        return Response({
            'status': 'success',
            'message': f'Задолженность очищена с {old_debt} до 0',
            'new_debt': network_node.debt
        })
