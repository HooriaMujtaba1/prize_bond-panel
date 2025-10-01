from rest_framework import serializers
from apps.deposits.models.deposit import DepositRequest

class DepositRequestSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.name', read_only=True)
    user_phone = serializers.CharField(source='user.phone', read_only=True)

    class Meta:
        model = DepositRequest
        fields = [
            'id', 'user_name', 'user_phone',
            'account_name', 'account_number', 'payment_method',
            'amount', 'status', 'created_at'
        ]
