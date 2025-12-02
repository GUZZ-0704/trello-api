from django.urls import include, path
from rest_framework import routers

from trelloapp.apis import (
    ProjectViewSet, ProjectMemberViewSet, BoardViewSet, ListViewSet,
    TaskViewSet, TaskAssignmentViewSet, ActivityLogViewSet,
    UserPointsViewSet, AchievementViewSet, UserAchievementViewSet,
    UserStreakViewSet, FocusSessionViewSet, TeamMissionViewSet,
    MissionTaskViewSet, MissionContributionViewSet, MonthlyScoreViewSet,
    LoginEventViewSet, TeamMissionProgressViewSet,
)


router = routers.DefaultRouter()

router.register(r"user-streaks", UserStreakViewSet, basename="user-streaks")
router.register(r"user-points", UserPointsViewSet, basename="user-points")
router.register(r"user-achievements", UserAchievementViewSet, basename="user-achievements")

router.register(r"achievements", AchievementViewSet, basename="achievements")
router.register(r"focus-sessions", FocusSessionViewSet, basename="focus-sessions")

router.register(r"projects", ProjectViewSet, basename="projects")
router.register(r"project-members", ProjectMemberViewSet, basename="project-members")

router.register(r"boards", BoardViewSet, basename="boards")
router.register(r"lists", ListViewSet, basename="lists")

router.register(r"tasks", TaskViewSet, basename="tasks")
router.register(r"task-assignments", TaskAssignmentViewSet, basename="task-assignments")
router.register(r"activity-logs", ActivityLogViewSet, basename="activity-logs")

router.register(r"team-missions", TeamMissionViewSet, basename="team-missions")
router.register(r"mission-tasks", MissionTaskViewSet, basename="mission-tasks")
router.register(r"mission-contributions", MissionContributionViewSet, basename="mission-contributions")
router.register(r"monthly-scores", MonthlyScoreViewSet, basename="monthly-scores")
router.register(r"login-events", LoginEventViewSet, basename="login-events")
router.register(r"team-missions-progress", TeamMissionProgressViewSet, basename="team-missions-progress")



urlpatterns = [
    path("", include(router.urls)),
]