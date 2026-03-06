from django.db import models
from django.conf import settings
from vm_management.models import VM

class Project(models.Model):
    PROJECT_TYPES = (
        ('IaaS', 'Infrastructure as a Service'),
        ('SaaS', 'Software as a Service'),
        ('PaaS', 'Platform as a Service'),
    )

    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    project_type = models.CharField(max_length=10, choices=PROJECT_TYPES)
    vm_assigned = models.ForeignKey(VM, on_delete=models.SET_NULL, null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.project_type} - {self.user.email}"

class FileModel(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    )

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    vm = models.ForeignKey(VM, on_delete=models.CASCADE)
    file_name = models.CharField(max_length=255)
    encrypted_file_path = models.FileField(upload_to='encrypted_files/')
    upload_time = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    file_size = models.BigIntegerField() # size in bytes

    def __str__(self):
        return self.file_name
