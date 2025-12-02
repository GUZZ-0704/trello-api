from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from trelloapp.apis import ActivityLogSerializer
from trelloapp.models import ActivityLog


class ActivityLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ActivityLog.objects.all()
    serializer_class = ActivityLogSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["user", "event_type", "task"]
    search_fields = ["event_type"]
    ordering_fields = ["timestamp"]
