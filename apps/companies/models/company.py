from django.db import models
from apps.users.models.user_profile import UserProfile

class Company(models.Model):
    name = models.CharField(max_length=150, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class UserCompanyInteraction(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='interactions')
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='user_hits')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'company')  # prevent duplicate hits

    def __str__(self):
        return f"{self.user.name} -> {self.company.name}"
