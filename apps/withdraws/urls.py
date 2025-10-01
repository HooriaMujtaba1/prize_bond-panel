from django.urls import path
from apps.withdraws.views.withdraw_views import (
    WithdrawRequestCreateView,
    WithdrawRequestListView,
    WithdrawRequestUpdateStatusView,
)

urlpatterns = [
    # User endpoint
    path("create/", WithdrawRequestCreateView.as_view(), name="withdraw-create"),

    # Admin endpoints
    path("", WithdrawRequestListView.as_view(), name="withdraw-list"),
    path("<int:pk>/status/", WithdrawRequestUpdateStatusView.as_view(), name="withdraw-status-update"),
]
