# admin.py
from django.contrib import admin
from .models import BugReport

@admin.register(BugReport)
class BugReportAdmin(admin.ModelAdmin):
    list_display = ('title', 'user', 'severity', 'resolved', 'created_at')
    list_filter = ('severity', 'resolved')
    search_fields = ('title', 'description', 'user__username')
