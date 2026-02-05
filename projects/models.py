from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone
from datetime import timedelta

class User(AbstractUser):
    ROLE_CHOICES = (
        ('ADMIN', 'Admin'),
        ('MANAGER', 'Manager'),
        ('USER', 'User'),
    )
    
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='USER')

    class Meta:
        db_table = 'auth_user'


class Project(models.Model):
    STATUS_CHOICES = (
        ('CREATED', 'Created'),
        ('IN_PROGRESS', 'In Progress'),
        ('OVERDUE', 'Overdue'),
        ('COMPLETED', 'Completed'),
    )
    
    project_name = models.CharField(max_length=255)
    project_description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='CREATED')
    hours_consumed = models.IntegerField(default=0)
    start_date = models.DateField()
    end_date = models.DateField()
    user_assigned = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, related_name='projects_assigned')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.project_name

    class Meta:
        db_table = 'projects_project'


class Task(models.Model):
    STATUS_CHOICES = (
        ('CREATED', 'Created'),
        ('IN_PROGRESS', 'In Progress'),
        ('OVERDUE', 'Overdue'),
        ('COMPLETED', 'Completed'),
    )
    
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    task_name = models.CharField(max_length=255)
    task_description = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='CREATED')
    hours_consumed = models.IntegerField(default=0)
    user_assigned = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='tasks_assigned')
    start_date = models.DateField()
    end_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.task_name

    class Meta:
        db_table = 'projects_task'
    