from django.contrib import admin
from .models import RecruitRequest

@admin.register(RecruitRequest)
class RecruitRequestAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "city", "specialty", "created_at")
    search_fields = ("name", "phone", "city", "specialty", "message")

