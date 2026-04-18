from django.db import models


class InputLog(models.Model):
    name = models.CharField(max_length=100)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}: {self.message[:50]}"


class ViolationLog(models.Model):
    VIOLATION_TYPES = [
        ('NO_FACE', 'No Face Detected'),
        ('MULTIPLE_FACES', 'Multiple Faces Detected'),
        ('TAB_SWITCH', 'Tab Switched'),
        ('LOOK_AWAY', 'Looking Away'),
    ]
    
    name = models.CharField(max_length=100)
    violation_type = models.CharField(max_length=20, choices=VIOLATION_TYPES)
    details = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.get_violation_type_display()} at {self.created_at}"