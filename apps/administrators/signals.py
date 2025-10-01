from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models.administrator import Administrator


@receiver(post_save, sender=User)
def create_administrator_for_superuser(sender, instance, created, **kwargs):
    # Agar superuser create hua hai aur uska Administrator record nahi hai
    if created and instance.is_superuser:
        Administrator.objects.create(user=instance, role="superadmin")
