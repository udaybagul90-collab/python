from authapp.models import *
from authapp.serializer import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.authentication import (
    BasicAuthentication,
    TokenAuthentication,
    SessionAuthentication
)
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from authapp.permissions import IsPremiumUser


class PlaylistAPI(APIView):

    authentication_classes = [
        BasicAuthentication
    ]

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        playlists = Playlist.objects.all()

        serializer = PlaylistSerializer(
            playlists,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class OrderAPI(APIView):

    authentication_classes = [
        TokenAuthentication
    ]

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        orders = Order.objects.all()

        serializer = OrderSerializer(
            orders,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )


class CartAPI(APIView):

    authentication_classes = [
        SessionAuthentication
    ]

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        carts = Cart.objects.all()

        serializer = CartSerializer(
            carts,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    def post(self, request):

        serializer = CartSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class TicketAPI(APIView):

    authentication_classes = [
        SessionAuthentication,
        TokenAuthentication
    ]

    permission_classes = [
        IsPremiumUser
    ]

    def get(self, request):

        tickets = Ticket.objects.all()

        serializer = TicketSerializer(
            tickets,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )