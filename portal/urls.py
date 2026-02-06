from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    path("", include(("sitepages.urls", "sitepages"), namespace="sitepages")),
    path("news/", include(("news.urls", "news"), namespace="news")),
    path("media/", include(("mediahub.urls", "mediahub"), namespace="mediahub")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
