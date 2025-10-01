from rest_framework import serializers
from apps.users.models.user_profile import UserProfile

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'name', 'city', 'phone', 'balance', 'created_at']
        read_only_fields = ['id', 'balance', 'created_at']
