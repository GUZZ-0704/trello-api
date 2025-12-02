from django.conf import settings
from django.db import models

from trelloapp.models.task import Task


class ActivityLog(models.Model):
    class EventType(models.TextChoices):
        CREATE = "create", "Create Task"
        MOVE = "move", "Move Task"
        COMPLETE = "complete", "Complete Task"
        FOCUS = "focus", "Focus Ritual Completed"
        LOGIN = "login", "User Login"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="activity_logs")
    task = models.ForeignKey(Task, null=True, blank=True, on_delete=models.SET_NULL, related_name="activity_logs")
    event_type = models.CharField(max_length=20, choices=EventType.choices)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.event_type}"

    class Meta:
        db_table = "activity_log"
        indexes = [
            models.Index(fields=["user"]),
            models.Index(fields=["event_type"]),
            models.Index(fields=["timestamp"]),
        ]
