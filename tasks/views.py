from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Task
from .serializers import TaskSerializer
from projects.permissions import IsManager
from .serializers import TaskStatusSerializer


class TaskListCreateView(generics.ListCreateAPIView):
    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = ["status", "priority", "project"]
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "priority", "status"]

    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsManager]

    def get_queryset(self):
        return Task.objects.filter(
            project__manager=self.request.user
        ).select_related("project", "assigned_to").order_by("id")

    def perform_create(self, serializer):
        serializer.save()

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsManager]

    def get_queryset(self):
        return Task.objects.filter(
            project__manager=self.request.user
        )

class DeveloperTaskListView(generics.ListAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = ["status", "priority", "project"]
    search_fields = ["title", "description"]
    ordering_fields = ["created_at", "priority", "status"]

    def get_queryset(self):
        return Task.objects.filter(
            assigned_to=self.request.user
        ).select_related("project").order_by("id")

class DeveloperTaskStatusUpdateView(generics.UpdateAPIView):
    serializer_class = TaskStatusSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(
            assigned_to=self.request.user
        )