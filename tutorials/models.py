import os
from django.db import models
from django.utils import timezone

class Tutorial(models.Model):
    DEPARTMENT_CHOICES = [
        ('mechanical', 'Mechanical Engineering'),
        ('civil', 'Civil Engineering'),
        ('water_resources', 'Water Resources Engineering'),
        ('electrical', 'Electrical Engineering'),
    ]
    
    LEVEL_CHOICES = [
        ('easy', 'Easy / Beginner'),
        ('intermediate', 'Intermediate'),
        ('expert', 'Expert / Advanced'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    department = models.CharField(max_length=30, choices=DEPARTMENT_CHOICES, default='mechanical')
    difficulty_level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default='easy')
    video_file = models.FileField(upload_to='videos/')
    resource_file = models.FileField(upload_to='resources/', blank=True, null=True)
    allow_video_download = models.BooleanField(default=False, verbose_name="Allow video download?")
    allow_file_download = models.BooleanField(default=True, verbose_name="Allow file download?")
    expires_at = models.DateTimeField(blank=True, null=True, verbose_name="Expiration Date/Time")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.get_department_display()}] {self.title}"

    def get_file_extension(self):
        if self.resource_file:
            name, extension = os.path.splitext(self.resource_file.name)
            return extension.lower()
        return None


class SoftwareResource(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='software_pics/')
    download_url = models.URLField(max_length=500, verbose_name="External Download Link or File URL")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


# --- DOUBLE CHECK THIS CLASS IS EXACTLY HERE ---
class SupportTicket(models.Model):
    STATUS_CHOICES = [
        ('solved', 'Solved Patch'),
        ('investigating', 'Investigating'),
    ]

    title = models.CharField(max_length=250)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='investigating')
    
    helpful_count = models.IntegerField(default=0)
    worked_count = models.IntegerField(default=0)
    issues_count = models.IntegerField(default=0)
    
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"[{self.get_status_display()}] {self.title}"