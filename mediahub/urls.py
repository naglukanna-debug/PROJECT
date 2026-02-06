from django.urls import path
from . import views

app_name = "mediahub"

urlpatterns = [
    path("", views.index, name="index"),
]

