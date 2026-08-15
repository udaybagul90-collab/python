from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from restaourant.models import *
from restaourant.serializer import *


class restaurentAPI(APIView):

    # GET ALL RESTAURENTS
    def get(self, request):
        restaurents = Restaurent.objects.all()
        serializer = RestaurentSerializer(restaurents, many=True)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # CREATE RESTAURENT
    def post(self, request):
        serializer = RestaurentSerializer(data=request.data)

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


class restaurentDetailAPI(APIView):

    # GET SINGLE RESTAURENT
    def get(self, request, id):
        restaurent = Restaurent.objects.get(id=id)

        serializer = RestaurentSerializer(restaurent)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # UPDATE FULL RESTAURENT
    def put(self, request, id):
        restaurent = Restaurent.objects.get(id=id)

        serializer = RestaurentSerializer(
            restaurent,
            data=request.data
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # UPDATE PARTIAL RESTAURENT
    def patch(self, request, id):
        restaurent = Restaurent.objects.get(id=id)

        serializer = RestaurentSerializer(
            restaurent,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()

            return Response(
                serializer.data,
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # DELETE RESTAURENT
    def delete(self, request, id):
        restaurent = Restaurent.objects.get(id=id)

        restaurent.delete()

        return Response(
            {"message": "Restaurent deleted successfully"},
            status=status.HTTP_200_OK
        )