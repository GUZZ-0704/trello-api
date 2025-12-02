from django.db import models

from trelloapp.models.project import Project


class TeamMission(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="missions")
    name = models.CharField(max_length=200)
    description = models.TextField()
    goal_type = models.CharField(max_length=50)
    goal_value = models.PositiveIntegerField()
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=20, default="active")

    def __str__(self):
        return self.name

    class Meta:
        db_table = "team_mission"
        indexes = [
            models.Index(fields=["project"]),
            models.Index(fields=["status"]),
        ]
