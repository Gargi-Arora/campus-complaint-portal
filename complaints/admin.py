from django.contrib import admin
from .models import Complaint


@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ["title", "student", "category", "urgency", "status", "duplicate_of", "created_at"]
    list_filter = ["status", "urgency", "category"]
    search_fields = ["title", "description"]
    list_editable = ["category", "urgency", "status"]