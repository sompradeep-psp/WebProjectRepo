from django.db import models

# Create your models here.
from django.conf import settings

from tasks.models import WorkItem


class DailyUpdate(models.Model):

    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="daily_updates"
    )

    task = models.ForeignKey(
        WorkItem,
        on_delete=models.CASCADE,
        related_name="daily_updates"
    )

    date = models.DateField()

    work_done = models.TextField()

    blockers = models.TextField(
        blank=True
    )

    next_steps = models.TextField(
        blank=True
    )

    hours_spent = models.DecimalField(
        max_digits=4,
        decimal_places=1
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.employee} - {self.date}"

class WeeklyReport(models.Model):

    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="weekly_reports"
    )

    week_start = models.DateField()

    week_end = models.DateField()

    accomplishments = models.TextField()

    blockers = models.TextField(
        blank=True
    )

    next_week_plan = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.employee} - {self.week_start}"
