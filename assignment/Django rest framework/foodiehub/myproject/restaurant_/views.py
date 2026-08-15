from django.shortcuts import render
from rest_framework import viewsets
from restaurant_.models import *
from restaurant_.serializer import *
from rest_framework.views import status
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.filters import OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend


# Create your views here.

class RestaurantPagination(LimitOffsetPagination):
    default_limit = 3

class RestaurantViewSet(viewsets.ModelViewSet):
    queryset = Restaurant.objects.all()
    serializer_class = RestaurantSerializer
    pagination_class = RestaurantPagination

    filter_backends = [DjangoFilterBackend, OrderingFilter]

    filterset_fields = [
        'cuisine'
    ]

    ordering_fields = [
        'name',
        'cuisine'
    ]