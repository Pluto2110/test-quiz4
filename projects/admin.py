from django.contrib import admin
from .models import User, Project, Task

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'role')
    list_filter = ('role',)
    search_fields = ('username', 'email')

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('project_name', 'status', 'user_assigned', 'hours_consumed', 'start_date', 'end_date')
    list_filter = ('status', 'start_date')
    search_fields = ('project_name',)

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('task_name', 'project', 'status', 'user_assigned', 'hours_consumed', 'start_date', 'end_date')
    list_filter = ('status', 'project', 'start_date')
    search_fields = ('task_name',)
