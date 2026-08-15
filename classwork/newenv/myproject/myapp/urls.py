from django.urls import path
from myapp.views import *

urlpatterns = [
    path("", index, name='index'),
    path("about", index, name="about"),
    path("contact", index, name="contact")
]