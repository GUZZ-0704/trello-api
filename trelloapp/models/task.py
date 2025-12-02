from django.conf import settings
from django.db import models
from trelloapp.models.board import List

class Task(models.Model):
    list = models.ForeignKey(List, on_delete=models.CASCADE, related_name="tasks")
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="tasks_created"
    )
    due_date = models.DateField(null=True, blank=True)
    priority = models.CharField(max_length=20, default="normal")
    status = models.CharField(max_length=20, default="pending")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        db_table = "task"
        indexes = [
            models.Index(fields=["list"]),
            models.Index(fields=["due_date"]),
            models.Index(fields=["priority"]),
        ]
