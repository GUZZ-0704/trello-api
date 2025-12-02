from django.db import models
from django.conf import settings

class LoginEvent(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="login_events"
    )
    date = models.DateField(auto_now_add=True)

    class Meta:
        db_table = "login_event"
        ordering = ["-date"]

    def __str__(self):
        return f"{self.user} - {self.date}"
