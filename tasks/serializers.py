from rest_framework import serializers

from .models import WorkItem
class WorkItemSerializer(serializers.ModelSerializer):

    project_name = serializers.CharField(
        source="project.name",
        read_only=True
    )

    class Meta:
        model = WorkItem

        fields = [
            "id",
            "title",
            "description",
            "project",
            "project_name",
            "status",
            "priority",
            "due_date",
        ]
