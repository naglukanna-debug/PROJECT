from django.shortcuts import render, get_object_or_404
from .models import NewsPost

def index(request):
    posts = NewsPost.objects.filter(status="published").order_by("-published_at", "-created_at")
    return render(request, "news/index.html", {"posts": posts})

def detail(request, slug):
    post = get_object_or_404(NewsPost, slug=slug, status="published")
    return render(request, "news/detail.html", {"post": post})

