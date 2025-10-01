from rest_framework import serializers
from apps.withdraws.models.withdraw import WithdrawRequest


class WithdrawRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = WithdrawRequest
        fields = [
            'id',
            'user',
            'account_name',
            'account_number',
            'payment_method',
            'amount',
            'status',
            'created_at',
            'updated_at',
        ]
        read_only_fields = ['id', 'status', 'created_at', 'updated_at']
