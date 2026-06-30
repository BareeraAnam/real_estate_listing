from rest_framework import serializers

from .models import Lead


class LeadSerializer(serializers.ModelSerializer):

    class Meta:
        model = Lead

        fields = [
            "id",
            "user",
            "name",
            "email",
            "phone_number",
            "message",
            "status",
            "created_at",
            "updated_at",
        ]