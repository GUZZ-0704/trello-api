from django.db import models

from trelloapp.models.task import Task
from trelloapp.models.team_missions import TeamMission


class MissionTask(models.Model):
    mission = models.ForeignKey(TeamMission, on_delete=models.CASCADE, related_name="mission_tasks")
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name="missions")

    def __str__(self):
        return f"{self.mission} -> {self.task}"

    class Meta:
        db_table = "mission_task"
        constraints = [
            models.UniqueConstraint(fields=["mission", "task"], name="uniq_mission_task")
        ]
