from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from trelloapp.apis import FocusSessionSerializer
from trelloapp.models import FocusSession, UserPoints, ActivityLog


class FocusSessionViewSet(viewsets.ModelViewSet):
    queryset = FocusSession.objects.all()
    serializer_class = FocusSessionSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["user", "task", "status"]

    def perform_create(self, serializer):
        session = serializer.save(user=self.request.user)

        if session.status == FocusSession.Status.COMPLETED:
            UserPoints.objects.create(
                user=self.request.user,
                points=8,
                reason="Ritual completado"
            )

            ActivityLog.objects.create(
                user=self.request.user,
                task=session.task,
                event_type=ActivityLog.EventType.FOCUS
            )
