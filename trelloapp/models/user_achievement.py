from django.conf import settings
from django.db import models

from trelloapp.models.achievements import Achievement


class UserAchievement(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="achievements")
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE, related_name="users")
    earned_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.achievement}"

    class Meta:
        db_table = "user_achievement"
        constraints = [
            models.UniqueConstraint(fields=["user", "achievement"], name="uniq_user_achievement")
        ]
        indexes = [
            models.Index(fields=["user"]),
        ]
