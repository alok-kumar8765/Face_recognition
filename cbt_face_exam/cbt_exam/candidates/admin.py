# admin.py
from django.contrib import admin
from .models import Candidate

@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('id', 'name','registration_id', 'created_at')
    #list_filter = ('severity', 'resolved')
    #search_fields = ('title', 'description', 'user__username')
