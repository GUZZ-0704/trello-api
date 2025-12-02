from django.db import models
from django.conf import settings

class UserStreak(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="streak")
    days = models.PositiveIntegerField(default=0)
    last_active_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.user} - {self.days} days"

    class Meta:
        db_table = "user_streak"
        indexes = [
            models.Index(fields=["days"]),
        ]
