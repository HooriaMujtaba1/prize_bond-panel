from rest_framework import serializers
from django.contrib.auth.models import User
from apps.administrators.models.administrator import Administrator


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email", "is_superuser", "is_staff"]


class AdministratorSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Administrator
        fields = ["id", "user", "phone", "role"]
