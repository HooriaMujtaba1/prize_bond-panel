from rest_framework import serializers
from apps.balances.models.balance import Balance


class BalanceSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source="user.username", read_only=True)
    user_phone = serializers.CharField(source="user.phone_number", read_only=True)

    class Meta:
        model = Balance
        fields = ["id", "user", "user_name", "user_phone", "amount", "updated_at"]
        read_only_fields = ["id", "user_name", "user_phone", "updated_at"]


class BalanceUpdateSerializer(serializers.ModelSerializer):
    """For admin to update user balances."""

    class Meta:
        model = Balance
        fields = ["amount"]
