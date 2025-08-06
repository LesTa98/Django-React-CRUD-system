from django.shortcuts import render
from django.contrib.auth.models

# Create your views here.
class CreateUserView(generics.CreateUserView):
    queryset = User.objects.all()
    serializer_class = User
    permission_classes = [AllowAny]