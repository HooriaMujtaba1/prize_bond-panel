from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView
from apps.withdraws.models.withdraw import WithdrawRequest
from apps.withdraws.serializers.withdraw_serializers import WithdrawRequestSerializer


# 🔹 1. User can create a withdrawal request
class WithdrawRequestCreateView(generics.CreateAPIView):
    queryset = WithdrawRequest.objects.all()
    serializer_class = WithdrawRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # Ensure request is linked to the logged-in user
        serializer.save(user=self.request.user)


# 🔹 2. Admin can list all withdrawal requests
class WithdrawRequestListView(generics.ListAPIView):
    queryset = WithdrawRequest.objects.all().order_by("-created_at")
    serializer_class = WithdrawRequestSerializer
    permission_classes = [permissions.IsAdminUser]


# 🔹 3. Admin can approve or reject withdrawal requests
class WithdrawRequestUpdateStatusView(APIView):
    permission_classes = [permissions.IsAdminUser]

    def patch(self, request, pk):
        try:
            withdraw_request = WithdrawRequest.objects.get(pk=pk)
        except WithdrawRequest.DoesNotExist:
            return Response({"error": "Withdraw request not found"}, status=status.HTTP_404_NOT_FOUND)

        status_choice = request.data.get("status")
        if status_choice not in ["pending", "approved", "rejected"]:
            return Response({"error": "Invalid status"}, status=status.HTTP_400_BAD_REQUEST)

        withdraw_request.status = status_choice
        withdraw_request.save()

        serializer = WithdrawRequestSerializer(withdraw_request)
        return Response(serializer.data, status=status.HTTP_200_OK)
