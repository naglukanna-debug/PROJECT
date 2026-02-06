from django.db import models
from django.core.exceptions import ValidationError


class MediaItem(models.Model):
    class Kind(models.TextChoices):
        PHOTO = "photo", "Photo"
        VIDEO = "video", "Video"

    SHOW_PLACES = [
        ("home", "Головна"),
        ("media", "Медіа"),
        ("training", "Підготовка"),
    ]

    title = models.CharField(max_length=220, blank=True)

    kind = models.CharField(
        max_length=16,
        choices=Kind.choices,
        default=Kind.PHOTO
    )

    # Для фото
    image = models.ImageField(
        upload_to="media/photos/",
        blank=True,
        null=True
    )

    # Для відео
    youtube_url = models.URLField(blank=True)

    show_on = models.CharField(
        max_length=20,
        choices=SHOW_PLACES,
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def clean(self):
        # Жорстка логіка: фото -> має бути image, відео -> має бути youtube_url
        if self.kind == self.Kind.PHOTO and not self.image:
            raise ValidationError({"image": "Для PHOTO потрібно завантажити зображення."})
        if self.kind == self.Kind.VIDEO and not self.youtube_url:
            raise ValidationError({"youtube_url": "Для VIDEO потрібно вказати YouTube URL."})

    def __str__(self):
        return self.title or f"{self.kind} #{self.pk}"
