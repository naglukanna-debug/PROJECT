from django.shortcuts import render
from .models import MediaItem

def index(request):
    items = MediaItem.objects.all()
    return render(request, "mediahub/index.html", {"items": items})

