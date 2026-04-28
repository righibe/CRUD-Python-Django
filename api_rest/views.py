from .models import User
from .serializers import UserSerializer

from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

import json


@api_view(['GET'])
def get_users(request):

    if request.method == 'GET':

        users = User.objects.all()

        serializer = UserSerializer(users, many=True)

        return Response(serializer.data)

    return Response({'message':'Nenhum usuário encontrado'}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_by_nick(request, user_nickname):

   try:
        user = User.objects.get(pk=user_nickname)
   except User.DoesNotExist:
        return Response({'message':'Nenhum usuário encontrado'}, status=status.HTTP_404_NOT_FOUND)





























#def databaseEmDjango():
    
#    data = User.objects.get(pk='user_nickname')        #objeto

#    data = User.objects.filter(user_age = '25')        #queryset

#    data = User.objects.exclude(user_age = '25')        #queryset

    #objects = []

    #for obj in data:
    #    objects.append()

#    data.save()

#    data.delete()    