from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from trelloapp.models import TeamMission, MissionContribution
from trelloapp.apis import TeamMissionSerializer

class TeamMissionProgressViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TeamMission.objects.all()
    serializer_class = TeamMissionSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=True, methods=["get"])
    def progress(self, request, pk=None):
        mission = self.get_object()
        contributions = MissionContribution.objects.filter(mission=mission)
        total_tasks = sum(c.completed_tasks for c in contributions)
        progress = min(total_tasks / mission.goal_value * 100, 100)
        return Response({
            "mission_id": mission.id,
            "mission_name": mission.name,
            "progress_percent": round(progress, 2)
        })
