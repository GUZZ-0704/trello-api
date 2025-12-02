from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from trelloapp.apis import BoardSerializer, ListSerializer
from trelloapp.models import Board, List


class BoardViewSet(viewsets.ModelViewSet):
    queryset = Board.objects.all()
    serializer_class = BoardSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["project"]
    search_fields = ["name"]
    ordering_fields = ["created_at"]

class ListViewSet(viewsets.ModelViewSet):
    queryset = List.objects.all()
    serializer_class = ListSerializer
    permission_classes = [IsAuthenticated]

    filterset_fields = ["board"]
    ordering_fields = ["order"]
