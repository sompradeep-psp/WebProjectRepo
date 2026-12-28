from django.shortcuts import render
from rest_framework.decorators import (
    api_view,
    permission_classes
)
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import WorkItem
from .serializers import WorkItemSerializer
@api_view(["GET"])
@permission_classes([IsAuthenticated])
def my_tasks(request):

    tasks = WorkItem.objects.filter(
        assigned_to=request.user
    ).select_related("project")

    serializer = WorkItemSerializer(
        tasks,
        many=True
    )

    return Response(serializer.data)
