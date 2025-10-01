from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from apps.companies.models.company import Company, UserCompanyInteraction
from apps.companies.serializers.company_serializers import CompanySerializer, UserCompanyInteractionSerializer

class CompanyListView(generics.ListAPIView):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    permission_classes = [IsAuthenticated]

class UserCompanyInteractionListView(generics.ListAPIView):
    queryset = UserCompanyInteraction.objects.all().order_by('-created_at')
    serializer_class = UserCompanyInteractionSerializer
    permission_classes = [IsAuthenticated]
