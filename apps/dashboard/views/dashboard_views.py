from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

# Import models from other apps
from apps.users.models import UserProfile
from apps.administrators.models.administrator import Administrator
from apps.notifications.models.notification import Notification
from apps.deposits.models.deposit import DepositRequest
from apps.withdraws.models.withdraw import WithdrawRequest
from apps.companies.models.company import Company

class DashboardSummaryView(APIView):
    permission_classes = [IsAuthenticated]  # Only admin can access

    def get(self, request):
        """
        Returns summary stats for the admin dashboard.
        """
        data = {
            "total_users": UserProfile.objects.count(),
            "total_admins": Administrator.objects.count(),
            "pending_deposits": DepositRequest.objects.filter(status='pending').count(),
            "pending_withdraws": WithdrawRequest.objects.filter(status='pending').count(),
            "notifications_count": Notification.objects.count(),
            "total_companies": Company.objects.count(),
        }
        return Response(data)
