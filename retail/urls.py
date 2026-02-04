from django.urls import path, include
from rest_framework.routers import DefaultRouter
from retail.views import NetworkNodeViewSet

router = DefaultRouter()
router.register(r'network-nodes', NetworkNodeViewSet, basename='networknode')

app_name = 'retail'

urlpatterns = [
    path('', include(router.urls)),
]
