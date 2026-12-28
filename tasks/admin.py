from django.contrib import admin
from .models import WorkItem
# Register your models here.
@admin.register(WorkItem)
class WorkItemAdmin(admin.ModelAdmin):

    list_display = [
        "title",
        "project",
        "assigned_to",
        "status",
        "priority",
        "due_date",
    ]

    list_filter = [
        "status",
        "priority",
        "project",
    ]
