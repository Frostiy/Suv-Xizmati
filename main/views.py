from rest_framework import status
from rest_framework.generics import ListAPIView, ListCreateAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from django.http import Http404
from django.shortcuts import get_object_or_404

from .serializers import *
from .models import *

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .models import Suv
from .serializers import SuvSerializer


class SuvAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        suvlar = Suv.objects.all()
        serializer = SuvSerializer(suvlar, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SuvSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response({
                "success": True,
                "data": serializer.data,
                "message": "Suv created successfully!"
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class SuvPutDestroyRetrieve(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return Suv.objects.get(pk=pk)
        except Suv.DoesNotExist:
            raise Http404


    def put(self, request, pk):
        suv = self.get_object(pk)
        serializer = SuvSerializer(suv, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({
                "success": True,
                "data": serializer.data
            }
            )
        return Response({
            "success": False,
            "errors": serializer.errors
        })

    def get(self, request, pk):
        suv = self.get_object(pk)
        if not suv:
            return Response({"error": "Topilmadi"}, status=404)

        serializer = SuvSerializer(suv)
        return Response(serializer.data)

    def delete(self, request, pk):
        suv = self.get_object(pk)
        suv.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class MijozAPIView(APIView):
    permission_classes = [IsAuthenticated]


    def get(self, request):
        mijozlar = Mijoz.objects.all()

        ism = request.query_params.get('ism')
        tel = request.query_params.get('tel')

        if ism:
            mijozlar = mijozlar.filter(ism__icontains=ism)

        if tel:
            mijozlar = mijozlar.filter(tel__icontains=tel)

        serializer = MijozSerializer(mijozlar, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = MijozSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=201)
        return Response(serializer.errors, status=400)

class MijozRetrievePutDestroyAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return Mijoz.objects.get(pk=pk)
        except Mijoz.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        mijoz = self.get_object(pk)
        if not mijoz:
            return Response({"error": "Not found"}, status=404)

        serializer = MijozSerializer(mijoz)
        return Response(serializer.data)

    def put(self, request, pk):
        mijoz = self.get_object(pk)
        if not mijoz:
            return Response({"error": "Not found!!"}, status=404)

        serializer = MijozSerializer(mijoz, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=400)

    def delete(self, request, pk):
        mijoz = self.get_object(pk)
        if not mijoz:
            return Response({"error": "Not found !!"}, status=404)

        mijoz.delete()
        return Response({"message": "Successfully deleted!!!"}, status=204)

class BuyurtmaListCreateAPIView(ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    queryset = Suv.objects.all()
    serializer_class = SuvSerializer

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Admin
from .serializers import AdminSerializer


class AdminListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        admins = Admin.objects.all()
        serializer = AdminSerializer(admins, many=True)
        return Response(serializer.data)


class AdminRetrieveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return Admin.objects.get(pk=pk)
        except Admin.DoesNotExist:
            return None

    def get(self, request, pk):
        admin = self.get_object(pk)
        if not admin:
            return Response({"error": "Admin topilmadi"}, status=404)

        serializer = AdminSerializer(admin)
        return Response(serializer.data)

from .models import Haydovchi
from .serializers import HaydovchiSerializer


class HaydovchiListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        haydovchilar = Haydovchi.objects.all()
        serializer = HaydovchiSerializer(haydovchilar, many=True)
        return Response(serializer.data)


class HaydovchiRetrieveAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return Haydovchi.objects.get(pk=pk)
        except Haydovchi.DoesNotExist:
            return None

    def get(self, request, pk):
        haydovchi = self.get_object(pk)
        if not haydovchi:
            return Response({"error": "Haydovchi topilmadi"}, status=404)

        serializer = HaydovchiSerializer(haydovchi)
        return Response(serializer.data)