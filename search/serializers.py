from rest_framework import serializers


class PropertySearchSerializer(serializers.Serializer):
    query = serializers.CharField(required=False)
    min_price = serializers.IntegerField(required=False)
    max_price = serializers.IntegerField(required=False)
    bedrooms = serializers.IntegerField(required=False)