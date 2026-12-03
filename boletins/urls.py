from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import BoletimViewSet, resumo


router = DefaultRouter()

router.register(
    'boletins',
    BoletimViewSet,
    basename='boletim'
)

urlpatterns = [
    path('resumo/', resumo),
    path('', include(router.urls)),
]