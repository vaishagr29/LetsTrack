from django.urls import path
from .views import TaskListCreateView,TaskDetailView, DeveloperTaskListView, DeveloperTaskStatusUpdateView

urlpatterns = [
    path("", TaskListCreateView.as_view(), name="task-list-create"),
    path("<int:pk>/", TaskDetailView.as_view(), name="task-detail"),
    path("my-tasks/", DeveloperTaskListView.as_view(), name="my-tasks"),
    path("<int:pk>/update-status/", DeveloperTaskStatusUpdateView.as_view(), name="update-task-status"),
]