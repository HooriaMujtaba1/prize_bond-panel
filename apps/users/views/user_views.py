from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from apps.users.models.user_profile import UserProfile
from apps.users.serializers.user_serializers import UserProfileSerializer

class UserListView(generics.ListAPIView):
    """
    Returns all users fetched from the mobile app.
    Admin can view all user details except passcode.
    """
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticated]
