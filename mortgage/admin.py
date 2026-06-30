from django.contrib import admin

# Register your models here.
from .models import MortgageCalculation


@admin.register(
    MortgageCalculation
)
class MortgageCalculationAdmin(
    admin.ModelAdmin
):

    list_display = (
        "id",
        "loan_amount",
        "interest_rate",
        "years",
        "monthly_payment",
    )