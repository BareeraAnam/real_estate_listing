from django.db import models

# Create your models here.
class MortgageCalculation(models.Model):

    loan_amount = models.DecimalField(max_digits=12,decimal_places=2)
    interest_rate = models.DecimalField(max_digits=5,decimal_places=2)
    years = models.PositiveIntegerField()
    monthly_payment = models.DecimalField(max_digits=12,decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Loan {self.loan_amount}"