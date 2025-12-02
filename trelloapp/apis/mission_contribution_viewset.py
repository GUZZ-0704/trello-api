from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from trelloapp.apis import MissionContributionSerializer
from trelloapp.models import MissionContribution


class MissionContributionViewSet(viewsets.ModelViewSet):
    queryset = MissionContribution.objects.all()
    serializer_class = MissionContributionSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["mission", "user"]
    ordering_fields = ["-completed_tasks", "-bonus_points"]
