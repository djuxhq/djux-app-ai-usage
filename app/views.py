from rest_framework import permissions, viewsets

from .models import AiUsageRecord
from .serializers import AiUsageRecordSerializer


class AiUsageRecordViewSet(viewsets.ModelViewSet):
    serializer_class = AiUsageRecordSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
    lookup_field = "slug"

    def get_queryset(self):
        queryset = AiUsageRecord.objects.select_related("owner")
        status_value = self.request.query_params.get("status")
        if status_value:
            queryset = queryset.filter(status=status_value)
        return queryset

    def perform_create(self, serializer):
        owner = self.request.user if self.request.user.is_authenticated else None
        serializer.save(owner=owner)
