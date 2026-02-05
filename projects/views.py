from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from django.utils import timezone

from .models import User, Project, Task
from .serializers import (
    UserSerializer, UserCreateSerializer, ProjectSerializer, ProjectCreateSerializer,
    TaskSerializer, TaskCreateSerializer
)
from .permissions import IsAdmin, IsAdminOrManager, IsAdminOrAssignedManager, IsAdminOrAssignedManagerOrAssignedUser

class UserViewSet(viewsets.ModelViewSet):
   
    queryset = User.objects.all()
    permission_classes = [IsAuthenticated, IsAdmin]

    def get_serializer_class(self):
        if self.action == 'create':
            return UserCreateSerializer
        return UserSerializer

class ProjectViewSet(viewsets.ModelViewSet):
   
    serializer_class = ProjectSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        
        if user.role == 'ADMIN':
            return Project.objects.all()
        elif user.role == 'MANAGER':
            return Project.objects.filter(user_assigned=user)
        else:  
            return Project.objects.filter(tasks__user_assigned=user).distinct()

    def get_serializer_class(self):
        if self.action == 'create':
            return ProjectCreateSerializer
        return ProjectSerializer

    def create(self, request, *args, **kwargs):
        permission = IsAdmin()
        if not permission.has_permission(request, self):
            return Response(
                {"detail": "Only admin can create projects."},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().create(request, *args, **kwargs)

    def retrieve(self, request, *args, **kwargs):
        project = self.get_object()
        permission = IsAdminOrAssignedManagerOrAssignedUser()
        if not permission.has_object_permission(request, self, project):
            return Response(
                {"detail": "You do not have permission to access this project."},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().retrieve(request, *args, **kwargs)

class TaskViewSet(viewsets.ModelViewSet):
   
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        project_id = self.kwargs.get('project_id')
        if project_id:
            return Task.objects.filter(project_id=project_id)
        return Task.objects.all()

    def get_serializer_class(self):
        if self.action == 'create':
            return TaskCreateSerializer
        return TaskSerializer

    def create(self, request, *args, **kwargs):
        # Check if user is admin or manager
        permission = IsAdminOrManager()
        if not permission.has_permission(request, self):
            return Response(
                {"detail": "Only admin and manager can create tasks."},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Get project
        project_id = self.kwargs.get('project_id')
        try:
            project = Project.objects.get(id=project_id)
        except Project.DoesNotExist:
            return Response(
                {"detail": "Project not found."},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Check if user has access to the project
        if request.user.role == 'MANAGER' and project.user_assigned != request.user:
            return Response(
                {"detail": "You do not have permission to create tasks in this project."},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # For managers, filter user_assigned to only show users with USER role
        if request.user.role == 'MANAGER':
            self.get_serializer_class().Meta.fields = ('task_name', 'task_description', 'user_assigned_id', 'start_date', 'end_date')
        
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        task = serializer.save(project=project)
        
        return Response(
            TaskSerializer(task).data,
            status=status.HTTP_201_CREATED
        )

