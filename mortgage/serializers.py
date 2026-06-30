from rest_framework import serializers
from .models import MortgageCalculation


class MortgageCalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = MortgageCalculation
        fields = "__all__"


class MortgageCalculatorSerializer(serializers.Serializer):
    loan_amount = serializers.FloatField()
    interest_rate = serializers.FloatField()
    years = serializers.IntegerField()