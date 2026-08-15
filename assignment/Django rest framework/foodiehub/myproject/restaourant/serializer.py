from rest_framework import serializers
from restaourant.models import * 

class RestaurentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Restaurent
        fields = '__all__'
