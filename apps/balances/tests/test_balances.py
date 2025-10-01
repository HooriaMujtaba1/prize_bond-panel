import pytest
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from apps.balances.models.balance import Balance
from apps.users.models import User


@pytest.mark.django_db
class TestBalanceAPI:

    def setup_method(self):
        self.client = APIClient()

        # Create normal user
        self.user = User.objects.create_user(
            phone_number="1234567890",
            username="user1",
            password="pass1234"
        )
        self.user_balance = Balance.objects.create(user=self.user, amount=100.00)

        # Create admin
        self.admin = User.objects.create_superuser(
            phone_number="9876543210",
            username="admin",
            password="adminpass"
        )
        self.admin_balance = Balance.objects.create(user=self.admin, amount=500.00)

    def test_user_can_view_their_own_balance(self):
        self.client.force_authenticate(user=self.user)
        url = reverse("balance-detail")
        response = self.client.get(url)
        assert response.status_code == status.HTTP_200_OK
        assert response.data["amount"] == "100.00"

    def test_user_cannot_access_balance_list(self):
        self.client.force_authenticate(user=self.user)
        url = reverse("balance-list")
        response = self.client.get(url)
        assert response.status_code == status.HTTP_403_FORBIDDEN

    def test_admin_can_view_all_balances(self):
        self.client.force_authenticate(user=self.admin)
        url = reverse("balance-list")
        response = self.client.get(url)
        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) >= 2

    def test_admin_can_update_user_balance(self):
        self.client.force_authenticate(user=self.admin)
        url = reverse("balance-update", kwargs={"pk": self.user_balance.id})
        response = self.client.patch(url, {"amount": "200.00"}, format="json")
        assert response.status_code == status.HTTP_200_OK

        self.user_balance.refresh_from_db()
        assert str(self.user_balance.amount) == "200.00"

    def test_non_admin_cannot_update_balance(self):
        self.client.force_authenticate(user=self.user)
        url = reverse("balance-update", kwargs={"pk": self.user_balance.id})
        response = self.client.patch(url, {"amount": "300.00"}, format="json")
        assert response.status_code == status.HTTP_403_FORBIDDEN
