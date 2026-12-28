from django.conf import settings
from django.db import models


class Complaint(models.Model):
    class Category(models.TextChoices):
        HOSTEL = "hostel", "Hostel"
        MESS = "mess", "Mess"
        WIFI = "wifi", "Wi-Fi"
        CLASSROOM = "classroom", "Classroom"
        SAFETY = "safety", "Safety"
        OTHER = "other", "Other"

    class Urgency(models.TextChoices):
        LOW = "low", "Low"
        MEDIUM = "medium", "Medium"
        HIGH = "high", "High"

    class Status(models.TextChoices):
        OPEN = "open", "Open"
        IN_PROGRESS = "in_progress", "In progress"
        RESOLVED = "resolved", "Resolved"

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=Category, default=Category.OTHER)
    urgency = models.CharField(max_length=10, choices=Urgency, default=Urgency.LOW)
    status = models.CharField(max_length=20, choices=Status, default=Status.OPEN)
    created_at = models.DateTimeField(auto_now_add=True)
    duplicate_of = models.ForeignKey("self", null=True, blank=True, on_delete=models.SET_NULL)

    def __str__(self):
        return self.title