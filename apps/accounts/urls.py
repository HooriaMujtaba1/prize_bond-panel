from django.urls import path
from .views.auth_views import RegisterAdminView, LoginAdminView

urlpatterns = [
    path('admin/signup/', RegisterAdminView.as_view(), name='admin-signup'),
    path('admin/login/', LoginAdminView.as_view(), name='admin-login'),
]
