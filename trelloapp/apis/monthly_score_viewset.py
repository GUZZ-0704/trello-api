from datetime import date
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response

from .serializers import MonthlyScoreSerializer
from ..models import MonthlyScore


class MonthlyScoreViewSet(viewsets.ModelViewSet):
    queryset = MonthlyScore.objects.all().select_related("user")
    serializer_class = MonthlyScoreSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=False, methods=["get"], url_path="me")
    def my_scores(self, request):
        user = request.user
        scores = MonthlyScore.objects.filter(user=user).order_by("-year", "-month")
        serializer = self.get_serializer(scores, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=["get"], url_path="current")
    def current_month(self, request):
        today = date.today()
        score, _ = MonthlyScore.objects.get_or_create(
            user=request.user,
            year=today.year,
            month=today.month,
            defaults={"points": 0},
        )
        serializer = self.get_serializer(score)
        return Response(serializer.data)

    @action(detail=False, methods=["get"], url_path="rank")
    def ranking(self, request):
        year = int(request.query_params.get("year", date.today().year))
        month = int(request.query_params.get("month", date.today().month))

        scores = MonthlyScore.objects.filter(year=year, month=month).order_by("-points")
        serializer = self.get_serializer(scores, many=True)
        return Response(serializer.data)

    def perform_create(self, serializer):
        return serializer.save(user=self.request.user)
