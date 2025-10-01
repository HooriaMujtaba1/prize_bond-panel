from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from apps.deposits.models.deposit import DepositRequest
from apps.deposits.serializers.deposit_serializers import DepositRequestSerializer

class DepositRequestListCreateView(generics.ListCreateAPIView):
    """
    Users create deposit requests, admins list them.
    """
    queryset = DepositRequest.objects.all().order_by('-created_at')
    serializer_class = DepositRequestSerializer
    permission_classes = [IsAuthenticated]

class DepositRequestUpdateView(generics.UpdateAPIView):
    """
    Admin updates deposit request status (approve/reject).
    """
    queryset = DepositRequest.objects.all()
    serializer_class = DepositRequestSerializer
    permission_classes = [IsAuthenticated]
