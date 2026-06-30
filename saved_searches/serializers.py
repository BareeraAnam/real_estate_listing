from rest_framework import serializers
from .models import SavedSearch

class SavedSearchSerializer(serializers.ModelSerializer):

    class Meta:
        model = SavedSearch
        fields = "__all__"