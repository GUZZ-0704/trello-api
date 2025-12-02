from rest_framework import serializers
from django.contrib.auth import get_user_model

from trelloapp.models import (
    Project, ProjectMember, Board, List, Task, TaskAssignment,
    ActivityLog, UserPoints, Achievement, UserAchievement,
    UserStreak, FocusSession, TeamMission, MissionTask,
    MissionContribution, MonthlyScore
)
from trelloapp.models.login_event import LoginEvent

User = get_user_model()


class UserMiniSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]

class ProjectSerializer(serializers.ModelSerializer):
    created_by_id = serializers.PrimaryKeyRelatedField(source="created_by", read_only=True)
    created_by_detail = UserMiniSerializer(source="created_by", read_only=True)

    class Meta:
        model = Project
        fields = [
            "id", "name", "description",
            "created_by_id", "created_by_detail",
            "created_at"
        ]


class ProjectMemberSerializer(serializers.ModelSerializer):
    user_id = serializers.PrimaryKeyRelatedField(source="user", read_only=True)
    user_detail = UserMiniSerializer(source="user", read_only=True)
    project_id = serializers.PrimaryKeyRelatedField(source="project", read_only=True)

    class Meta:
        model = ProjectMember
        fields = [
            "id",
            "project_id",
            "user_id", "user_detail",
            "role",
            "joined_at"
        ]

class BoardSerializer(serializers.ModelSerializer):
    project_id = serializers.PrimaryKeyRelatedField(source="project", read_only=True)
    project_detail = ProjectSerializer(source="project", read_only=True)

    class Meta:
        model = Board
        fields = [
            "id",
            "name",
            "project_id", "project_detail",
            "created_at",
        ]


class ListSerializer(serializers.ModelSerializer):
    board_id = serializers.PrimaryKeyRelatedField(source="board", read_only=True)
    board_detail = BoardSerializer(source="board", read_only=True)

    class Meta:
        model = List
        fields = [
            "id",
            "name",
            "order",
            "board_id", "board_detail"
        ]

class TaskSerializer(serializers.ModelSerializer):
    list_id = serializers.PrimaryKeyRelatedField(source="list", read_only=True)
    list_detail = ListSerializer(source="list", read_only=True)

    created_by_id = serializers.PrimaryKeyRelatedField(source="created_by", read_only=True)
    created_by_detail = UserMiniSerializer(source="created_by", read_only=True)

    class Meta:
        model = Task
        fields = [
            "id", "title", "description",
            "due_date", "priority",
            "created_at",
            "list_id", "list_detail",
            "created_by_id", "created_by_detail"
        ]


class TaskAssignmentSerializer(serializers.ModelSerializer):
    task_id = serializers.PrimaryKeyRelatedField(source="task", read_only=True)
    task_detail = TaskSerializer(source="task", read_only=True)

    user_id = serializers.PrimaryKeyRelatedField(source="user", read_only=True)
    user_detail = UserMiniSerializer(source="user", read_only=True)

    class Meta:
        model = TaskAssignment
        fields = [
            "id",
            "task_id", "task_detail",
            "user_id", "user_detail",
            "assigned_at"
        ]

class ActivityLogSerializer(serializers.ModelSerializer):
    user_id = serializers.PrimaryKeyRelatedField(source="user", read_only=True)
    user_detail = UserMiniSerializer(source="user", read_only=True)

    task_id = serializers.PrimaryKeyRelatedField(source="task", read_only=True)
    task_detail = TaskSerializer(source="task", read_only=True)

    class Meta:
        model = ActivityLog
        fields = [
            "id",
            "user_id", "user_detail",
            "task_id", "task_detail",
            "event_type",
            "timestamp"
        ]

class UserPointsSerializer(serializers.ModelSerializer):
    user_id = serializers.PrimaryKeyRelatedField(source="user", read_only=True)
    user_detail = UserMiniSerializer(source="user", read_only=True)

    class Meta:
        model = UserPoints
        fields = [
            "id",
            "user_id", "user_detail",
            "points",
            "reason",
            "created_at"
        ]


class AchievementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Achievement
        fields = ["id", "name", "description", "icon"]


class UserAchievementSerializer(serializers.ModelSerializer):
    user_id = serializers.PrimaryKeyRelatedField(source="user", read_only=True)
    user_detail = UserMiniSerializer(source="user", read_only=True)

    achievement_id = serializers.PrimaryKeyRelatedField(source="achievement", read_only=True)
    achievement_detail = AchievementSerializer(source="achievement", read_only=True)

    class Meta:
        model = UserAchievement
        fields = [
            "id",
            "user_id", "user_detail",
            "achievement_id", "achievement_detail",
            "earned_at"
        ]

class UserStreakSerializer(serializers.ModelSerializer):
    user_id = serializers.PrimaryKeyRelatedField(source="user", read_only=True)
    user_detail = UserMiniSerializer(source="user", read_only=True)

    class Meta:
        model = UserStreak
        fields = [
            "id",
            "user_id", "user_detail",
            "days",
            "last_active_date"
        ]

class FocusSessionSerializer(serializers.ModelSerializer):
    user_id = serializers.PrimaryKeyRelatedField(source="user", read_only=True)
    user_detail = UserMiniSerializer(source="user", read_only=True)

    task_id = serializers.PrimaryKeyRelatedField(source="task", read_only=True)
    task_detail = TaskSerializer(source="task", read_only=True)

    class Meta:
        model = FocusSession
        fields = [
            "id",
            "user_id", "user_detail",
            "task_id", "task_detail",
            "duration_minutes",
            "status",
            "created_at"
        ]

class TeamMissionSerializer(serializers.ModelSerializer):
    project_id = serializers.PrimaryKeyRelatedField(source="project", read_only=True)
    project_detail = ProjectSerializer(source="project", read_only=True)

    class Meta:
        model = TeamMission
        fields = [
            "id",
            "name",
            "description",
            "goal_type",
            "goal_value",
            "start_date",
            "end_date",
            "status",
            "project_id", "project_detail"
        ]

class MissionTaskSerializer(serializers.ModelSerializer):
    mission_id = serializers.PrimaryKeyRelatedField(source="mission", read_only=True)
    mission_detail = TeamMissionSerializer(source="mission", read_only=True)

    task_id = serializers.PrimaryKeyRelatedField(source="task", read_only=True)
    task_detail = TaskSerializer(source="task", read_only=True)

    class Meta:
        model = MissionTask
        fields = [
            "id",
            "mission_id", "mission_detail",
            "task_id", "task_detail",
        ]

class MissionContributionSerializer(serializers.ModelSerializer):
    mission_id = serializers.PrimaryKeyRelatedField(source="mission", read_only=True)
    mission_detail = TeamMissionSerializer(source="mission", read_only=True)

    user_id = serializers.PrimaryKeyRelatedField(source="user", read_only=True)
    user_detail = UserMiniSerializer(source="user", read_only=True)

    class Meta:
        model = MissionContribution
        fields = [
            "id",
            "mission_id", "mission_detail",
            "user_id", "user_detail",
            "completed_tasks",
            "bonus_points"
        ]


class MonthlyScoreSerializer(serializers.ModelSerializer):
    user_id = serializers.PrimaryKeyRelatedField(source="user", read_only=True)
    user_detail = UserMiniSerializer(source="user", read_only=True)

    class Meta:
        model = MonthlyScore
        fields = [
            "id",
            "user_id",
            "user_detail",
            "year",
            "month",
            "points",
            "created_at",
            "updated_at",
        ]

class LoginEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = LoginEvent
        fields = ["id", "user", "date"]
        read_only_fields = ["user", "date"]