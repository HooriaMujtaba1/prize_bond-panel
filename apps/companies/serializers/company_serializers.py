from rest_framework import serializers
from apps.companies.models.company import Company, UserCompanyInteraction

class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ['id', 'name', 'created_at']

class UserCompanyInteractionSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source='user.name', read_only=True)
    user_phone = serializers.CharField(source='user.phone', read_only=True)
    company_name = serializers.CharField(source='company.name', read_only=True)

    class Meta:
        model = UserCompanyInteraction
        fields = ['id', 'user_name', 'user_phone', 'company_name', 'created_at']
