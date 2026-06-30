from django.db import models

# Create your models here.

class SearchHistory(models.Model):
    user = models.ForeignKey("accounts.User",on_delete=models.CASCADE,related_name="search_history")
    query = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.query