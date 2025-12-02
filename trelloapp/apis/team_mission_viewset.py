from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from trelloapp.apis import TeamMissionSerializer
from trelloapp.models import TeamMission


class TeamMissionViewSet(viewsets.ModelViewSet):
    queryset = TeamMission.objects.all()
    serializer_class = TeamMissionSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["project", "status"]
    search_fields = ["name"]
    ordering_fields = ["start_date", "end_date"]
