from django.db import models
from django.conf import settings

class VM(models.Model):
    STATUS_CHOICES = (
        ('available', 'Available'),
        ('allocated', 'Allocated'),
    )

    vm_name = models.CharField(max_length=255)
    cpu = models.CharField(max_length=100)  # e.g., "4 Cores"
    ram = models.CharField(max_length=100)  # e.g., "16 GB"
    disk = models.CharField(max_length=100)  # e.g., "500 GB"
    network = models.CharField(max_length=100) # e.g., "1 Gbps"
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, limit_choices_to={'role': 'admin'})
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.vm_name
