from django.contrib.auth import get_user_model, authenticate
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

User = get_user_model()


class RegisterAdminView(APIView):
    """
    POST /api/admin/signup/
    Creates a new admin (superuser) account.
    """
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response(
                {"error": "Username and password are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if User.objects.filter(username=username).exists():
            return Response(
                {"error": "Username already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = User.objects.create_superuser(username=username, password=password)

        return Response(
            {"message": "Admin registered successfully", "username": user.username},
            status=status.HTTP_201_CREATED
        )


class LoginAdminView(APIView):
    """
    POST /api/admin/login/
    Authenticates an admin user.
    """
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")

        if not username or not password:
            return Response(
                {"error": "Username and password are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = authenticate(request, username=username, password=password)

        if user is None or not user.is_superuser:
            return Response(
                {"error": "Invalid credentials or not an admin"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        return Response(
            {"message": "Login successful", "username": user.username},
            status=status.HTTP_200_OK
        )
