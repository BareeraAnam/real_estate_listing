from django.urls import path

from .views import (PropertySearchAPIView,FacetedSearchAPIView,SuggestionAPIView,)

urlpatterns = [
    path("",PropertySearchAPIView.as_view(),name="property-search"),
    path("facets/",FacetedSearchAPIView.as_view(),name="faceted-search"),
    path("suggestions/",SuggestionAPIView.as_view(),name="suggestions"),
]