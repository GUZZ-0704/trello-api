from django.conf import settings
from django.db import models

from trelloapp.models.team_missions import TeamMission


class MissionContribution(models.Model):
    mission = models.ForeignKey(TeamMission, on_delete=models.CASCADE, related_name="contributions")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="mission_contributions")
    completed_tasks = models.PositiveIntegerField(default=0)
    bonus_points = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.user} in {self.mission}"

    class Meta:
        db_table = "mission_contribution"
        constraints = [
            models.UniqueConstraint(fields=["mission", "user"], name="uniq_mission_user")
        ]
        indexes = [
            models.Index(fields=["mission"]),
            models.Index(fields=["user"]),
            models.Index(fields=["-completed_tasks"]),
        ]
