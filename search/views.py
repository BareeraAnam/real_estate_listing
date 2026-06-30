from rest_framework.views import APIView
from rest_framework.response import Response
from properties.models import Property
from properties.serializers import PropertySerializer
from .documents import PropertyDocument  
from .models import SearchHistory      

class PropertySearchAPIView(APIView):
    def get(self, request):
        query = request.GET.get("q", "").strip()

        if not query:
            return Response([])

        
        if request.user.is_authenticated:
            SearchHistory.objects.create(user=request.user, query=query)

        
        search_query = PropertyDocument.search().query(
            "multi_match", 
            query=query, 
            fields=["title", "description", "property_type"]
        )
        
        
        properties = search_query.to_queryset()

        serializer = PropertySerializer(properties, many=True)
        return Response(serializer.data)


class FacetedSearchAPIView(APIView):
    def get(self, request):
        property_types = list(Property.objects.values_list("property_type", flat=True).distinct())
        locations = list(Property.objects.values_list("address", flat=True).distinct())
        bedrooms = list(Property.objects.values_list("bedrooms", flat=True).distinct())

        price = Property.objects.all()

        if not price.exists():
            return Response({
                "property_types": [], "locations": [], "bedrooms": [],
                "price_range": {"min": 0, "max": 0}
            })

        return Response({
            "property_types": property_types,
            "locations": locations,
            "bedrooms": bedrooms,
            "price_range": {
                "min": float(price.order_by("price").first().price),
                "max": float(price.order_by("-price").first().price),
            }
        })


class SuggestionAPIView(APIView):
    def get(self, request):
        query = request.GET.get("q", "").strip()

        if not query:
            return Response({"query": query, "suggestions": []})

        search_query = PropertyDocument.search().query("match_phrase_prefix", title=query)[:10]
        suggestions = [hit.title for hit in search_query]

        return Response({
            "query": query,
            "suggestions": list(set(suggestions)) # Duplicate hatane ke liye set kiya
        })