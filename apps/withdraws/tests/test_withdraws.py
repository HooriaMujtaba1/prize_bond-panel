import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from apps.withdraws.models.withdraw import Withdraw

User = get_user_model()


@pytest.mark.django_db
class TestWithdrawAPI:

    def setup_method(self):
        self.client = APIClient()
        # Create a test user
        self.user = User.objects.create_user(
            username="testuser",
            password="testpass123",
            phone_number="+923001234567"
        )
        self.client.force_authenticate(user=self.user)

    def test_create_withdraw_request(self):
        """User should be able to create a withdraw request"""
        data = {
            "account_name": "Test User",
            "account_number": "1234567890",
            "payment_method": "Bank Transfer",
            "amount": "5000.00"
        }
        response = self.client.post("/api/withdraws/create/", data, format="json")
        assert response.status_code == 201
        assert Withdraw.objects.count() == 1
        withdraw = Withdraw.objects.first()
        assert withdraw.amount == 5000.00
        assert withdraw.status == "pending"

    def test_list_withdraw_requests_as_admin(self):
        """Admin should see all withdraw requests"""
        # Create withdraw
        Withdraw.objects.create(
            user=self.user,
            account_name="Test User",
            account_number="1234567890",
            payment_method="Bank Transfer",
            amount=5000.00
        )

        # Create an admin
        admin = User.objects.create_superuser(
            username="admin",
            password="adminpass123",
            phone_number="+923009876543"
        )
        self.client.force_authenticate(user=admin)

        response = self.client.get("/api/withdraws/")
        assert response.status_code == 200
        assert len(response.data) == 1

    def test_update_withdraw_status(self):
        """Admin should be able to approve/reject withdraw request"""
        withdraw = Withdraw.objects.create(
            user=self.user,
            account_name="Test User",
            account_number="1234567890",
            payment_method="Bank Transfer",
            amount=5000.00
        )

        # Make admin
        admin = User.objects.create_superuser(
            username="admin",
            password="adminpass123",
            phone_number="+923009876543"
        )
        self.client.force_authenticate(user=admin)

        response = self.client.patch(f"/api/withdraws/{withdraw.id}/status/", {"status": "approved"})
        assert response.status_code == 200
        withdraw.refresh_from_db()
        assert withdraw.status == "approved"
