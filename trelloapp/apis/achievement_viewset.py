from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from trelloapp.apis import AchievementSerializer
from trelloapp.models import Achievement


class AchievementViewSet(viewsets.ModelViewSet):
    queryset = Achievement.objects.all()
    serializer_class = AchievementSerializer
    permission_classes = [IsAuthenticated]
