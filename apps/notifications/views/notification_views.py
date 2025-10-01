from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from apps.notifications.models.notification import Notification
from apps.notifications.serializers.notification_serializers import NotificationSerializer

class NotificationListCreateView(generics.ListCreateAPIView):
    """
    List all notifications or create a new one.
    """
    queryset = Notification.objects.all().order_by('-created_at')
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class NotificationRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    """
    Retrieve, update, or delete a notification.
    """
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]
