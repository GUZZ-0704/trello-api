from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from trelloapp.apis import ProjectSerializer, ProjectMemberSerializer
from trelloapp.models import Project, ProjectMember


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["created_by"]
    search_fields = ["name"]
    ordering_fields = ["created_at"]

    def perform_create(self, serializer):
        project = serializer.save(created_by=self.request.user)
        ProjectMember.objects.create(
            project=project,
            user=self.request.user,
            role=ProjectMember.Role.ADMIN
        )

class ProjectMemberViewSet(viewsets.ModelViewSet):
    queryset = ProjectMember.objects.all()
    serializer_class = ProjectMemberSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["project", "user", "role"]
    search_fields = ["user__username"]
