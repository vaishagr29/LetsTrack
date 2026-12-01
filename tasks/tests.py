from rest_framework.test import APITestCase
from rest_framework import status

from accounts.models import User
from projects.models import Project, Membership
from tasks.models import Task


class TaskAPITests(APITestCase):

    def setUp(self):
        # Create a manager
        self.manager = User.objects.create_user(
            username="testmanager",
            password="TestPass123!",
            role="manager"
        )

        # Create a developer
        self.developer = User.objects.create_user(
            username="testdeveloper",
            password="TestPass123!",
            role="developer"
        )

        # Create a project
        self.project = Project.objects.create(
            name="Test Project",
            description="Project for API testing",
            manager=self.manager
        )

        # Add developer to project
        Membership.objects.create(
            project=self.project,
            user=self.developer
        )

        # Create a task
        self.task = Task.objects.create(
            title="Test Task",
            project=self.project,
            assigned_to=self.developer
        )

    def test_manager_can_view_tasks(self):
        self.client.force_authenticate(user=self.manager)

        response = self.client.get("/api/tasks/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_developer_can_view_own_tasks(self):
        self.client.force_authenticate(user=self.developer)

        response = self.client.get("/api/tasks/my-tasks/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_developer_cannot_create_tasks(self):
        self.client.force_authenticate(user=self.developer)

        response = self.client.post("/api/tasks/", {
            "title": "Unauthorized Task",
            "project": self.project.id
        })

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_task_cannot_be_assigned_to_non_member(self):
        another_developer = User.objects.create_user(
        username="anotherdeveloper",
        password="TestPass123!",
        role="developer"
        )

        self.client.force_authenticate(user=self.manager)

        response = self.client.post("/api/tasks/", {
            "title": "Invalid Assignment",
            "project": self.project.id,
            "assigned_to": another_developer.id
        })

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_developer_can_update_own_task_status(self):
        self.client.force_authenticate(user=self.developer)

        response = self.client.patch(
            f"/api/tasks/{self.task.id}/update-status/",
            {"status": "in_progress"}
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.task.refresh_from_db()
        self.assertEqual(self.task.status, "in_progress")