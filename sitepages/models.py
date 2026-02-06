from django.db import models

class RecruitRequest(models.Model):
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=40)
    city = models.CharField(max_length=120, blank=True)
    specialty = models.CharField(max_length=120, blank=True)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} ({self.phone})"

