from rest_framework import serializers
from .models import Project
from .models import Membership
from accounts.models import User


class MembershipSerializer(serializers.ModelSerializer):

    class Meta:
        model = Membership
        fields = ["id", "project", "user", "joined_at"]
        read_only_fields = ["id", "joined_at"]

    def validate(self, data):
        project = data["project"]
        user = data["user"]

        if project.manager != self.context["request"].user:
            raise serializers.ValidationError(
                "You can only add members to your own projects."
            )

        if user.role != "developer":
            raise serializers.ValidationError(
                "Only developers can be added to projects."
            )

        if Membership.objects.filter(
            project=project, user=user
        ).exists():
            raise serializers.ValidationError(
                "This developer is already a member."
            )

        return data


class ProjectSerializer(serializers.ModelSerializer):

    class Meta:
        model = Project
        fields = [
            "id",
            "name",
            "description",
            "manager",
            "created_at"
        ]

        read_only_fields = ["id", "manager", "created_at"]