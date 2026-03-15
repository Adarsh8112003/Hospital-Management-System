from django.contrib.auth import authenticate
from django.contrib.auth.hashers import make_password
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import User
import requests


EMAIL_SERVICE_URL = "http://localhost:3000/sendEmail"


@api_view(['POST'])
def signup(request):

    user = User.objects.create(
        username=request.data['username'],
        email=request.data['email'],
        role=request.data['role'],
        password=make_password(request.data['password'])
    )

    requests.post(EMAIL_SERVICE_URL,json={
        "type":"SIGNUP_WELCOME",
        "email":user.email
    })

    return Response({"message":"user created"})


@api_view(['POST'])
def login(request):

    user = authenticate(
        username=request.data['username'],
        password=request.data['password']
    )

    if user:
        return Response({
            "message":"login success",
            "role":user.role
        })

    return Response({"error":"invalid credentials"})