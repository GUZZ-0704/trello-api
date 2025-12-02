from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from trelloapp.models import UserAchievement
from trelloapp.apis import UserAchievementSerializer

class UserAchievementViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = UserAchievementSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserAchievement.objects.filter(user=self.request.user).select_related("achievement")
