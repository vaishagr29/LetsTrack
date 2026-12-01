from rest_framework import serializers
from .models import Task
from projects.models import Membership


class TaskSerializer(serializers.ModelSerializer):

    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "description",
            "project",
            "assigned_to",
            "status",
            "priority",
            "created_at",
            "updated_at"
        ]

        read_only_fields = ["id", "created_at", "updated_at"]

    def validate(self, data):
        project = data.get(
        "project",
        self.instance.project if self.instance else None
        )

        assigned_to = data.get(
            "assigned_to",
            self.instance.assigned_to if self.instance else None
        )

        request = self.context.get("request")

        # Manager can access only their own projects
        if request and project.manager != request.user:
            raise serializers.ValidationError(
                "You can only manage tasks in your own projects."
            )

        # Assigned developer must belong to the project
        if assigned_to:
            is_member = Membership.objects.filter(
                project=project,
                user=assigned_to
            ).exists()

            if not is_member:
                raise serializers.ValidationError(
                    "The assigned developer must be a member of this project."
                )

        return data

class TaskStatusSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Task
        fields = ["status"]