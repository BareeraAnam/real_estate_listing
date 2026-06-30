from django.db import models

# Create your models here.
from django.conf import settings


class Agent(models.Model):

    user = models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="agent_profile")
    agency_name = models.CharField(max_length=255)
    bio = models.TextField(blank=True)
    experience = models.PositiveIntegerField(default=0)
    profile_image = models.ImageField(upload_to="agents/",blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.agency_name