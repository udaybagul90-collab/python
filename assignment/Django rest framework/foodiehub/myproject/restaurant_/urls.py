from django.urls import path, include
from restaurant_.views import *
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register('restaurants', RestaurantViewSet, basename='restaurants')

urlpatterns = [
    path('', include(router.urls))
]