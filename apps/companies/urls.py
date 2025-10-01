from django.urls import path
from apps.companies.views.company_views import CompanyListView, UserCompanyInteractionListView

urlpatterns = [
    path('', CompanyListView.as_view(), name='company-list'),
    path('interactions/', UserCompanyInteractionListView.as_view(), name='user-company-interactions'),
]
