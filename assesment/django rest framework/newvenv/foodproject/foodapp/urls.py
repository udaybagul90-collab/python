from django.urls import path, include
from foodapp.views import *
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register(
    "categories",
    CategoryViewSet,
    basename="Category"
)


urlpatterns = [
      path("", include(router.urls)),
]