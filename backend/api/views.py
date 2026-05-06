from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import User
from .serializers import UserSerializer

# REGISTER
@api_view(['POST'])
def register_user(request):
    data = request.data

    if User.objects.filter(username=data['username']).exists():
        return Response({"error": "User already exists"})

    user = User.objects.create(
        username=data['username'],
        password=data['password']
    )

    return Response({"message": "User registered successfully"})


# LOGIN
@api_view(['POST'])
def login_user(request):
    data = request.data

    try:
        user = User.objects.get(username=data['username'], password=data['password'])
        return Response({"message": "Login successful"})
    except User.DoesNotExist:
        return Response({"error": "Invalid credentials"})