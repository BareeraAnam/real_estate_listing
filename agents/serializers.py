from rest_framework import serializers
from .models import Agent

class AgentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Agent

        fields = [
            "id",
            "user",
            "agency_name",
            "bio",
            "experience",
            "profile_image",
            "created_at",
            "updated_at",
        ]