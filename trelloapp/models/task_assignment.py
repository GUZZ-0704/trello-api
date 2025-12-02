from django.conf import settings
from django.db import models

from trelloapp.models.task import Task


class TaskAssignment(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="assignments")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="assigned_tasks")
    assigned_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.task} -> {self.user}"

    class Meta:
        db_table = "task_assignment"
        constraints = [
            models.UniqueConstraint(fields=["task", "user"], name="uniq_task_user")
        ]
        indexes = [
            models.Index(fields=["task"]),
            models.Index(fields=["user"]),
        ]
