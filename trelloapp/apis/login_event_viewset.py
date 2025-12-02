from datetime import date, timedelta
from rest_framework import viewsets, permissions
from rest_framework.response import Response

from trelloapp.apis import LoginEventSerializer
from trelloapp.models import UserStreak
from trelloapp.models.login_event import LoginEvent


class LoginEventViewSet(viewsets.ModelViewSet):
    queryset = LoginEvent.objects.all().select_related("user")
    serializer_class = LoginEventSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        user = self.request.user
        today = date.today()

        streak_obj, _ = UserStreak.objects.get_or_create(user=user)

        last_date = streak_obj.last_login_date

        if last_date is None:
            streak_obj.current_streak = 1
            streak_obj.last_login_date = today
            streak_obj.save()
            serializer.save(user=user)
            return

        if last_date == today:
            serializer.save(user=user)
            return

        if last_date == today - timedelta(days=1):
            streak_obj.current_streak += 1
        else:
            streak_obj.current_streak = 1

        streak_obj.last_login_date = today
        streak_obj.save()

        serializer.save(user=user)
