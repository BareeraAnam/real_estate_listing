from django.urls import path

from .views import (NearbyPropertiesAPIView,DistanceSearchAPIView,MapSearchAPIView,BoundingBoxSearchAPIView,)

urlpatterns = [

    path("nearby/",NearbyPropertiesAPIView.as_view(),name="nearby-properties"),
    path("distance/",DistanceSearchAPIView.as_view(),name="distance-search"),
    path("map/",MapSearchAPIView.as_view(),name="map-search"),
    path("bounding-box/",BoundingBoxSearchAPIView.as_view(),name="bounding-box-search"),
]