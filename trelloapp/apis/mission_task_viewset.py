from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from trelloapp.apis import MissionTaskSerializer
from trelloapp.models import MissionTask


class MissionTaskViewSet(viewsets.ModelViewSet):
    queryset = MissionTask.objects.all()
    serializer_class = MissionTaskSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["mission", "task"]
