from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import DailyUpdate, WeeklyReport


admin.site.register(DailyUpdate)
admin.site.register(WeeklyReport)