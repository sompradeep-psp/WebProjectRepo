from django.shortcuts import render
from rest_framework.decorators import (
    api_view,
    permission_classes
)

from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import DailyUpdate
from .serializers import DailyUpdateSerializer


@api_view(["GET", "POST"])
@permission_classes([IsAuthenticated])
def daily_updates(request):

    if request.method == "GET":

        updates = DailyUpdate.objects.filter(
            employee=request.user
        ).order_by("-date")

        serializer = DailyUpdateSerializer(
            updates,
            many=True
        )

        return Response(serializer.data)

    serializer = DailyUpdateSerializer(
        data=request.data,
        context={"request": request}
    )

    if serializer.is_valid():

        update = serializer.save(
            employee=request.user
        )

        return Response(
            DailyUpdateSerializer(update).data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )
