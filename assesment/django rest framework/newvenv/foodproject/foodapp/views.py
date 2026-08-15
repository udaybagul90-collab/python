from django.shortcuts import render
from rest_framework import viewsets
from foodapp.serializer import *
from foodapp.models import *



# Create your views here.

class CategoryViewSet(viewsets.ModelViewSet):
   
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


