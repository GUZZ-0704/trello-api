from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator

class MonthlyScore(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="monthly_scores"
    )
    year = models.PositiveIntegerField()
    month = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(12)]
    )
    points = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "monthly_score"
        verbose_name = "Monthly Score"
        verbose_name_plural = "Monthly Scores"

        constraints = [
            models.UniqueConstraint(
                fields=["user", "year", "month"],
                name="unique_user_monthly_score"
            ),
        ]

        indexes = [
            models.Index(fields=["year", "month"]),
            models.Index(fields=["-points"]),
        ]

    def __str__(self):
        return f"{self.user_id} | {self.year}-{self.month:02d} | {self.points} pts"
