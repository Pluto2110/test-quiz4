from rest_framework import serializers
from .models import User, Project, Task
from django.utils import timezone

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'role')
        read_only_fields = ('id',)

class UserDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name', 'role')
        read_only_fields = ('id',)

class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password', 'role')
    
    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

class TaskSerializer(serializers.ModelSerializer):
    user_assigned = UserSerializer(read_only=True)
    user_assigned_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), 
        write_only=True, 
        required=False,
        source='user_assigned'
    )
    
    class Meta:
        model = Task
        fields = ('id', 'project', 'task_name', 'task_description', 'status', 'hours_consumed', 
                  'user_assigned', 'user_assigned_id', 'start_date', 'end_date', 'created_at', 'updated_at')
        read_only_fields = ('id', 'hours_consumed', 'created_at', 'updated_at')

class ProjectSerializer(serializers.ModelSerializer):
    user_assigned = UserSerializer(read_only=True)
    tasks = TaskSerializer(many=True, read_only=True)
    
    class Meta:
        model = Project
        fields = ('id', 'project_name', 'project_description', 'status', 'hours_consumed',
                  'start_date', 'end_date', 'user_assigned', 'tasks', 'created_at', 'updated_at')
        read_only_fields = ('id', 'status', 'hours_consumed', 'created_at', 'updated_at')

class ProjectCreateSerializer(serializers.ModelSerializer):
    user_assigned_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role='MANAGER'),
        write_only=True,
        required=True,
        source='user_assigned'
    )
    
    class Meta:
        model = Project
        fields = ('project_name', 'project_description', 'user_assigned_id', 'start_date', 'end_date')
    
    def create(self, validated_data):
        project = Project(**validated_data)
        
        today = timezone.now().date()
        if project.start_date == today:
            project.status = 'IN_PROGRESS'
        else:
            project.status = 'CREATED'
        
        project.save()
        return project

class TaskCreateSerializer(serializers.ModelSerializer):
    user_assigned_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role='USER'),
        write_only=True,
        required=False,
        source='user_assigned'
    )
    
    class Meta:
        model = Task
        fields = ('task_name', 'task_description', 'user_assigned_id', 'start_date', 'end_date')
    
    def create(self, validated_data):
        task = Task(**validated_data)
        
     
        today = timezone.now().date()
        if task.start_date == today:
            task.status = 'IN_PROGRESS'
        else:
            task.status = 'CREATED'
        
        task.save()
        return task
