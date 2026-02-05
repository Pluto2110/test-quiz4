from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Task, Project
from datetime import datetime

@receiver(post_save, sender=Task)
def calculate_task_hours(sender, instance, created, **kwargs):
  
    if instance.status == 'COMPLETED' and instance.hours_consumed == 0:
       
        completion_date = datetime.now().date()
        start_date = instance.start_date
        days_diff = (completion_date - start_date).days
        hours = max(days_diff * 24, 0) 
        
        if instance.hours_consumed == 0:
            Task.objects.filter(pk=instance.pk).update(hours_consumed=hours)


@receiver(post_save, sender=Task)
def update_project_hours(sender, instance, **kwargs):
 
    if instance and instance.project:
        project = instance.project
        total_hours = sum(task.hours_consumed for task in project.tasks.filter(status='COMPLETED'))
        
        if project.hours_consumed != total_hours:
            Project.objects.filter(pk=project.pk).update(hours_consumed=total_hours)
