from django.urls import path
from . import views

app_name = "sitepages"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("engineering/", views.engineering, name="engineering"),
    path("join/", views.join, name="join"),
    path("contacts/", views.contacts, name="contacts"),
]

