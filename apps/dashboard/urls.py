from django.urls import path
from .views.dashboard_views import DashboardSummaryView

urlpatterns = [
    path('', DashboardSummaryView.as_view(), name='dashboard-summary'),
]
