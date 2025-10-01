from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/accounts/', include('apps.accounts.urls')),
    path('api/administrators/', include('apps.administrators.urls')),
    path('api/users/', include('apps.users.urls')),
    path('api/notifications/', include('apps.notifications.urls')),
    path('api/companies/', include('apps.companies.urls')),
    path('api/deposits/', include('apps.deposits.urls')),
    path('api/withdraws/', include('apps.withdraws.urls')),
    path('api/balances/', include('apps.balances.urls')),
    path('api/dashboard/', include('apps.dashboard.urls')),
]
