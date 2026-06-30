from django.shortcuts import render

# Create your views here.
from properties.models import Property
from properties.serializers import PropertySerializer
from rest_framework.views import APIView
from rest_framework.response import Response


class NearbyPropertiesAPIView(APIView):

    def get(self, request):

        properties = Property.objects.all()

        serializer = PropertySerializer(
            properties,
            many=True
        )

        return Response(serializer.data)

class DistanceSearchAPIView(APIView):

    def get(self, request):

        properties = Property.objects.filter(price__gte=15000000)

        serializer = PropertySerializer(properties, many=True)

        return Response(serializer.data)


class MapSearchAPIView(APIView):

    def get(self, request):

        properties = Property.objects.all()

        data = [
            {
                "id": p.id,
                "title": p.title,
                "latitude": p.latitude,
                "longitude": p.longitude,
            }
            for p in properties
        ]

        return Response(data)

class BoundingBoxSearchAPIView(APIView):

    def get(self, request):

        properties = Property.objects.filter(property_type="house")

        serializer = PropertySerializer(properties, many=True)

        return Response(serializer.data)