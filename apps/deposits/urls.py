from django.urls import path
from apps.deposits.views.deposit_views import DepositRequestListCreateView, DepositRequestUpdateView

urlpatterns = [
    path('', DepositRequestListCreateView.as_view(), name='deposit-list-create'),
    path('<int:pk>/update/', DepositRequestUpdateView.as_view(), name='deposit-update'),
]
