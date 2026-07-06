from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AiUsageRecordViewSet


router = DefaultRouter()
router.register("usage", AiUsageRecordViewSet, basename="ai-usage")

urlpatterns = [
    path("", include(router.urls)),
]
