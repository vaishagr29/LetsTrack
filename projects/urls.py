from django.urls import path
from .views import ProjectListCreateView, ProjectDetailView, AddMemberView, ProjectMembersView

urlpatterns = [
    path("", ProjectListCreateView.as_view(), name="project-list-create"),
    path("<int:pk>/", ProjectDetailView.as_view(), name="project-detail"),
    path("members/", AddMemberView.as_view(), name="add-member"),
    path("<int:project_id>/members/", ProjectMembersView.as_view(), name="project-members"),
]