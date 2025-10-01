from rest_framework import generics, permissions
from apps.balances.models.balance import Balance
from apps.balances.serializers.balance_serializers import BalanceSerializer, BalanceUpdateSerializer


class BalanceDetailView(generics.RetrieveAPIView):
    """User can view their own balance."""
    serializer_class = BalanceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user.balance


class BalanceListView(generics.ListAPIView):
    """Admin can see all user balances."""
    queryset = Balance.objects.all().select_related("user")
    serializer_class = BalanceSerializer
    permission_classes = [permissions.IsAdminUser]


class BalanceUpdateView(generics.UpdateAPIView):
    """Admin updates a user's balance."""
    queryset = Balance.objects.all()
    serializer_class = BalanceUpdateSerializer
    permission_classes = [permissions.IsAdminUser]
