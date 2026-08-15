from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response


# Create your views here.



# JSON example:
# {
#     "name": "Samsung Galaxy S24",
#     "price": 74999
# }
#
# XML example:
# <product>
#     <name>Samsung Galaxy S24</name>
#     <price>74999</price>
# }

    
@api_view(['GET'])
def hello_spotify(request):
    return Response({'message':'Hello Spotify!'})


