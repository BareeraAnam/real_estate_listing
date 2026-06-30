from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .serializers import (
    MortgageCalculatorSerializer
)


class MortgageCalculatorAPIView(APIView):

    def post(self, request):

        serializer = MortgageCalculatorSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        loan_amount = serializer.validated_data[
            "loan_amount"
        ]

        interest_rate = serializer.validated_data[
            "interest_rate"
        ]

        years = serializer.validated_data[
            "years"
        ]

        monthly_interest = (
            interest_rate / 100
        ) / 12

        total_payments = years * 12

        monthly_payment = (
            loan_amount
            * monthly_interest
            * ((1 + monthly_interest)
               ** total_payments)
        ) / (
            ((1 + monthly_interest)
             ** total_payments) - 1
        )

        return Response(
            {
                "loan_amount": loan_amount,
                "interest_rate": interest_rate,
                "years": years,
                "monthly_payment": round(
                    monthly_payment,
                    2
                )
            },
            status=status.HTTP_200_OK
        )