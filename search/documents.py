from django_elasticsearch_dsl import (Document,fields)
from django_elasticsearch_dsl.registries import (registry)
from properties.models import Property


@registry.register_document
class PropertyDocument(Document):

    class Index:

        name = "properties"

    class Django:

        model = Property

        fields = [
            "id",
            "title",
            "description",
            "price",
            "bedrooms",
            "bathrooms",
            "area",
            "property_type",
        ]