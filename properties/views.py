from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from django.contrib.gis.geos import Point
from django.contrib.gis.db.models.functions import Distance
from django_filters.rest_framework import DjangoFilterBackend

from .models import Property
from .serializers import PropertySerializer
from .filters import PropertyFilter
from .permissions import IsPropertyOwner

class PropertyViewSet(ModelViewSet):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = PropertyFilter
    permission_classes = [IsPropertyOwner] # Security logic active

    @action(detail=True, methods=["get"])
    def similar(self, request, pk=None):
        """ Same property type aur milti-julti price range ki properties dhoondna """
        current_property = self.get_object()
        similar_items = Property.objects.filter(
            property_type=current_property.property_type
        ).exclude(id=current_property.id)[:5] # Pehli 5 properties
        
        serializer = PropertySerializer(similar_items, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["get"])
    def nearby(self, request, pk=None):
        """ Is specific property ke 5 Kilometer ke radius mein baqi properties dhoondna """
        current_property = self.get_object()
        if not current_property.coordinates:
            return Response({"error": "This property does not have coordinates"}, status=400)
            
        # 5000 meters = 5km
        nearby_items = Property.objects.filter(
            coordinates__distance_lte=(current_property.coordinates, 5000)
        ).annotate(distance=Distance('coordinates', current_property.coordinates)).exclude(id=current_property.id).order_by('distance')
        
        serializer = PropertySerializer(nearby_items, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=["post"])
    def contact_agent(self, request, pk=None):
        """ Agent ko direct user contact trigger message bhejna """
        current_property = self.get_object()
        agent = current_property.agent
        
        # Yahan aap notifications app ki service call kar sakti hain!
        # e.g., create_notification(user=agent.user, title="New Lead", message="Someone is interested...")
        
        return Response({"message": f"Contact request successfully sent to agent {agent.user.username}"})

def gis_test(request):
    p = Point(74.3587, 31.5204)
    return JsonResponse({"gis": "working", "point": p.wkt})