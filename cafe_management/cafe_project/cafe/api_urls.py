from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import MenuItemViewSet, OrderViewSet

router = DefaultRouter()
router.register(r'menu', MenuItemViewSet, basename='menu')
router.register(r'orders', OrderViewSet, basename='order')

urlpatterns = [
    path('', include(router.urls)),
]
