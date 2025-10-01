from rest_framework import serializers
from apps.notifications.models.notification import Notification

class NotificationSerializer(serializers.ModelSerializer):
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)

    class Meta:
        model = Notification
        fields = ['id', 'title', 'message', 'created_by_username', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_by_username', 'created_at', 'updated_at']
