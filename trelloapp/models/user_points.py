from django.conf import settings
from django.db import models


class UserPoints(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="points_logs")
    points = models.IntegerField()
    reason = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} +{self.points}"

    class Meta:
        db_table = "user_points"
        indexes = [
            models.Index(fields=["user"]),
            models.Index(fields=["-points"]),
        ]
