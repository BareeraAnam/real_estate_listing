import django_filters
from .models import Property

class PropertyFilter(django_filters.FilterSet):

    min_price = django_filters.NumberFilter(
        field_name="price",
        lookup_expr="gte"
    )

    max_price = django_filters.NumberFilter(
        field_name="price",
        lookup_expr="lte"
    )

    bedrooms = django_filters.NumberFilter(
        field_name="bedrooms"
    )

    class Meta:

        model = Property

        fields = [
            "property_type",
            "bedrooms",
        ]