from django.urls import path
from myapp.views import *

pathpatterns = [
    path('',index,name='index'),
]