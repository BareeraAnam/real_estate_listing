from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import PropertyViewSet, gis_test

router = DefaultRouter()
router.register("", PropertyViewSet, basename="properties")
urlpatterns = [
    path("gis-test/", gis_test),   # pehle ye
] + router.urls
