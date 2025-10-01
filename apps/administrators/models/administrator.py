from django.conf import settings
from django.db import models

class Administrator(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,  # 👈 yahan fix
        on_delete=models.CASCADE,
        related_name="administrator_profile"
    )
    role = models.CharField(max_length=100, default="Admin")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
