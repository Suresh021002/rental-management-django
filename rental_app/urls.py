from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import RuleViewSet, FeesViewSet, UnitViewSet, HealthCheck

router = DefaultRouter()
router.register('rules', RuleViewSet)
router.register('fees', FeesViewSet)
router.register('units', UnitViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('health/', HealthCheck.as_view()),
]
