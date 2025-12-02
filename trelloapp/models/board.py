from django.db import models

from trelloapp.models.project import Project


class Board(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="boards")
    name = models.CharField(max_length=150)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.project.name} - {self.name}"

    class Meta:
        db_table = "board"
        indexes = [
            models.Index(fields=["project"]),
        ]


class List(models.Model):
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name="lists")
    name = models.CharField(max_length=120)
    order = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.board.name} - {self.name}"

    class Meta:
        db_table = "list"
        ordering = ["order"]
        indexes = [
            models.Index(fields=["board"]),
            models.Index(fields=["order"]),
        ]
