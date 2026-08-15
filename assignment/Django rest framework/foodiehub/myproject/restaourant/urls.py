from django.urls import path
from restaourant.views import *

urlpatterns = [

    path(
        'restaurent/',
        restaurentAPI.as_view()
    ),

    path(
        'restaurent/<int:id>/',
        restaurentDetailAPI.as_view()
    ),

]