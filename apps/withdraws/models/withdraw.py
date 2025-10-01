from django.db import models
from django.conf import settings


class WithdrawRequest(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    # Link to user (assuming you already have a User model in apps/users/models/user.py)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name="withdraw_requests"
    )

    account_name = models.CharField(max_length=100)
    account_number = models.CharField(max_length=50)
    payment_method = models.CharField(max_length=50)  # e.g., JazzCash, EasyPaisa, Bank
    amount = models.DecimalField(max_digits=12, decimal_places=2)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Withdraw({self.user.username} - {self.amount} - {self.status})"
