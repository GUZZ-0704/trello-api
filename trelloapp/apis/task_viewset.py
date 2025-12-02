from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from trelloapp.apis import TaskSerializer
from trelloapp.models import Task, ActivityLog, UserPoints


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["list", "created_by", "priority"]
    search_fields = ["title"]
    ordering_fields = ["created_at", "due_date"]

    def perform_create(self, serializer):
        task = serializer.save(created_by=self.request.user)

        ActivityLog.objects.create(
            user=self.request.user,
            task=task,
            event_type=ActivityLog.EventType.CREATE
        )

        UserPoints.objects.create(
            user=self.request.user,
            points=5,
            reason="Crear tarea"
        )

    def move(self, request, pk=None):
        task = self.get_object()
        new_list_id = request.data.get("list")

        if not new_list_id:
            return Response({"error": "list field required"}, status=400)

        task.list_id = new_list_id
        task.save()

        ActivityLog.objects.create(
            user=request.user,
            task=task,
            event_type=ActivityLog.EventType.MOVE
        )

        return Response(TaskSerializer(task).data)

    def complete(self, request, pk=None):
        task = self.get_object()
        task.priority = "completed"
        task.save()

        ActivityLog.objects.create(
            user=request.user,
            task=task,
            event_type=ActivityLog.EventType.COMPLETE
        )

        UserPoints.objects.create(
            user=request.user,
            points=10,
            reason="Completar tarea"
        )

        return Response(TaskSerializer(task).data)
