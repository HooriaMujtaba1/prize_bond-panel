from django.db import models

class UserProfile(models.Model):
    name = models.CharField(max_length=150)
    city = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, unique=True)
    passcode = models.CharField(max_length=4)
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0.0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.phone})"
