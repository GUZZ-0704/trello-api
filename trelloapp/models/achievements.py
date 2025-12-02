from django.db import models


class Achievement(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField()
    icon = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "achievement"
        indexes = [
            models.Index(fields=["name"]),
        ]
