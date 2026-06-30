from django.urls import path

from .views import (
    MortgageCalculatorAPIView
)

urlpatterns = [
    path("calculate/",MortgageCalculatorAPIView.as_view(),name="mortgage-calculator")
]