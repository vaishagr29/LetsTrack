from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Project
from .serializers import ProjectSerializer
from .permissions import IsManager
from .models import Membership
from .serializers import MembershipSerializer

class ProjectMembersView(generics.ListAPIView):
    serializer_class = MembershipSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        project_id = self.kwargs["project_id"]

        return Membership.objects.filter(
            project_id=project_id
        ).select_related("user", "project")

class AddMemberView(generics.CreateAPIView):
    queryset = Membership.objects.all()
    serializer_class = MembershipSerializer
    permission_classes = [IsAuthenticated, IsManager]


class ProjectListCreateView(generics.ListCreateAPIView):

    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsManager]

    def get_queryset(self):
        return Project.objects.filter(manager=self.request.user)

    def perform_create(self, serializer):
        serializer.save(manager=self.request.user)

class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated, IsManager]

    def get_queryset(self):
        return Project.objects.filter(manager=self.request.user)