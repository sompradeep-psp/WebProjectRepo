from rest_framework import serializers

from .models import DailyUpdate


class DailyUpdateSerializer(serializers.ModelSerializer):

    class Meta:
        model = DailyUpdate

        fields = [
            "id",
            "task",
            "date",
            "work_done",
            "blockers",
            "next_steps",
            "hours_spent",
        ]

        read_only_fields = ["id"]

    def validate_task(self, value):

        request = self.context["request"]

        if value.assigned_to_id != request.user.id:
            raise serializers.ValidationError(
                "You can update only your assigned tasks."
            )

        return value

    def validate_hours_spent(self, value):

        if value < 0 or value > 24:
            raise serializers.ValidationError(
                "Hours must be between 0 and 24."
            )

        return value
