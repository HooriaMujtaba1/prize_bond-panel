from django.urls import path
from apps.administrators.views.administrator_views import AdministratorListView

urlpatterns = [
    path("", AdministratorListView.as_view(), name="administrator-list"),
]
