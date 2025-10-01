from django.urls import path
from apps.users.views.user_views import UserListView

urlpatterns = [
    path('', UserListView.as_view(), name='user-list'),
]
