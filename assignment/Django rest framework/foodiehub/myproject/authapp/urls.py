from django.urls import path
from .views import (
    PlaylistAPI,
    OrderAPI,
    CartAPI,
    TicketAPI
)


urlpatterns = [

    path(
        'playlists/',
        PlaylistAPI.as_view()
    ),

    path(
        'orders/',
        OrderAPI.as_view()
    ),

    path(
        'cart/',
        CartAPI.as_view()
    ),

    path(
        'tickets/',
        TicketAPI.as_view()
    ),
]