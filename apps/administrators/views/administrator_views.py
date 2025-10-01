from rest_framework import generics
from apps.administrators.models.administrator import Administrator
from apps.administrators.serializers.administrator_serializers import AdministratorSerializer
from rest_framework.permissions import AllowAny

class AdministratorListView(generics.ListAPIView):
    queryset = Administrator.objects.all()
    serializer_class = AdministratorSerializer
permission_classes = [AllowAny] 