from django.db import models

# Create your models here.
from django.db import models

class SavedSearch(models.Model):

    user = models.ForeignKey("accounts.User",on_delete=models.CASCADE,related_name="saved_searches")
    name = models.CharField(max_length=255)
    query = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name