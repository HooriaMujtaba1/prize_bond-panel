from django.urls import path
from apps.balances.views.balance_views import (
    BalanceDetailView,
    BalanceListView,
    BalanceUpdateView,
)

urlpatterns = [
    path("me/", BalanceDetailView.as_view(), name="balance-detail"),   # user balance
    path("", BalanceListView.as_view(), name="balance-list"),          # all balances (admin)
    path("<int:pk>/update/", BalanceUpdateView.as_view(), name="balance-update"),  # update user balance
]
