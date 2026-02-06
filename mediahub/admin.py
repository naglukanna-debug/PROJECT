from django.contrib import admin
from django.utils.html import format_html
from .models import MediaItem


@admin.register(MediaItem)
class MediaItemAdmin(admin.ModelAdmin):
    list_display = ("id", "thumb", "title", "kind", "show_on", "is_featured", "is_active", "created_at")
    list_filter = ("kind", "show_on", "is_featured", "is_active", "created_at")
    search_fields = ("title", "youtube_url")
    list_editable = ("show_on", "is_featured", "is_active")
    ordering = ("-created_at",)

    def thumb(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height:44px;border-radius:8px;" />', obj.image.url)
        return "—"
    thumb.short_description = "Preview"
