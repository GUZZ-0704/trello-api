from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from trelloapp.apis import TaskAssignmentSerializer
from trelloapp.models import TaskAssignment


class TaskAssignmentViewSet(viewsets.ModelViewSet):
    queryset = TaskAssignment.objects.all()
    serializer_class = TaskAssignmentSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["task", "user"]
