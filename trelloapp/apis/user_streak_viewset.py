from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from trelloapp.apis import UserStreakSerializer
from trelloapp.models import UserStreak


class UserStreakViewSet(viewsets.ModelViewSet):
    queryset = UserStreak.objects.all()
    serializer_class = UserStreakSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["user"]
