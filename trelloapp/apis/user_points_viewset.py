from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from trelloapp.apis import UserPointsSerializer
from trelloapp.models import UserPoints


class UserPointsViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = UserPoints.objects.all()
    serializer_class = UserPointsSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["user"]
    ordering_fields = ["-points", "created_at"]
