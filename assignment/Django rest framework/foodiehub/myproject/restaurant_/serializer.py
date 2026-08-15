from rest_framework import serializers
from restaurant_.models import *

class RestaurantSerializer(serializers.ModelSerializer):

    class Meta:
        model = Restaurant
        fields = '__all__'