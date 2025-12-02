from datetime import date, timedelta
from django.db import transaction

def check_and_award_achievements(user):
    from trelloapp.models import UserAchievement, Achievement
    achievements_awarded = []

    total_points = sum(ms.points for ms in user.monthly_scores.all())
    if total_points >= 100 and not UserAchievement.objects.filter(user=user, achievement__name="100 puntos acumulados").exists():
        achievement = Achievement.objects.get(name="100 puntos acumulados")
        UserAchievement.objects.create(user=user, achievement=achievement)
        achievements_awarded.append(achievement)

    if hasattr(user, 'streak') and user.streak.days >= 7 and not UserAchievement.objects.filter(user=user, achievement__name="Racha 7 días").exists():
        achievement = Achievement.objects.get(name="Racha 7 días")
        UserAchievement.objects.create(user=user, achievement=achievement)
        achievements_awarded.append(achievement)

    return achievements_awarded


def add_points(user, points: int, reason: str):
    if points <= 0:
        return []

    from trelloapp.models import UserPoints, MonthlyScore, UserStreak
    today = date.today()
    achievements_awarded = []

    with transaction.atomic():
        UserPoints.objects.create(user=user, points=points, reason=reason)

        month_score, created = MonthlyScore.objects.get_or_create(
            user=user,
            year=today.year,
            month=today.month,
            defaults={"points": points}
        )
        if not created:
            month_score.points += points
            month_score.save(update_fields=["points", "updated_at"])

        streak, created = (user.streak if hasattr(user, 'streak') else UserStreak.objects.get_or_create(user=user)[0])
        if streak.last_active_date == today:
            pass
        else:
            if streak.last_active_date == today - timedelta(days=1):
                streak.days += 1
            else:
                streak.days = 1
            streak.last_active_date = today
            streak.save(update_fields=["days", "last_active_date"])

        achievements_awarded = check_and_award_achievements(user)

    return achievements_awarded


def update_mission_progress(user, task):
    from trelloapp.models import MissionContribution
    awarded_achievements = []

    missions = task.missions.all()
    with transaction.atomic():
        for mission in missions:
            contribution, _ = MissionContribution.objects.get_or_create(
                user=user,
                mission=mission,
                defaults={"completed_tasks": 0, "bonus_points": 0}
            )

            contribution.completed_tasks += 1
            bonus_points = 5
            contribution.bonus_points += bonus_points
            contribution.save(update_fields=["completed_tasks", "bonus_points"])

            from .points import add_points
            achievements = add_points(user, bonus_points, f"Contribución a misión: {mission.name}")
            awarded_achievements.extend(achievements)

    return awarded_achievements
