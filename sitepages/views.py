from django.shortcuts import render, redirect
from django.contrib import messages

from news.models import NewsPost
from mediahub.models import MediaItem

from .forms import RecruitRequestForm
from .telegram import send_to_telegram


def home(request):
    posts = NewsPost.objects.filter(status="published").order_by("-published_at", "-created_at")[:3]
    media = MediaItem.objects.filter(kind="photo").order_by("-created_at")[:8]
    return render(request, "sitepages/home.html", {"posts": posts, "media": media})


def about(request):
    return render(request, "sitepages/about.html")


def engineering(request):
    return render(request, "sitepages/engineering.html")


def contacts(request):
    return render(request, "sitepages/contacts.html")


def join(request):
    if request.method == "POST":
        form = RecruitRequestForm(request.POST)
        if form.is_valid():
            obj = form.save()

            text = (
                "Нова заявка (33 ПОЛК ДШВ)\n"
                f"Ім'я: {obj.name}\n"
                f"Телефон: {obj.phone}\n"
                f"Місто: {obj.city}\n"
                f"Спеціальність: {obj.specialty}\n"
                f"Повідомлення: {obj.message}"
            )
            send_to_telegram(text)

            messages.success(request, "Заявку отримано. Ми зв’яжемося з вами.")
            return redirect("sitepages:join")
    else:
        form = RecruitRequestForm()

    return render(request, "sitepages/join.html", {"form": form})

