from django.db import models

# Create your models here.
from django.contrib.gis.db import models

class Property(models.Model):

    PROPERTY_TYPES = (
        ("house", "House"),
        ("apartment", "Apartment"),
        ("villa", "Villa"),
    )
    title = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=12,decimal_places=2)
    bedrooms = models.PositiveIntegerField()
    bathrooms = models.PositiveIntegerField()
    area = models.PositiveIntegerField()
    property_type = models.CharField(max_length=20,choices=PROPERTY_TYPES)
    address = models.CharField(max_length=255)
    latitude = models.FloatField(null=True,blank=True)
    longitude = models.FloatField(null=True,blank=True)
    agent = models.ForeignKey("agents.Agent",on_delete=models.CASCADE,related_name="properties")
    created_at = models.DateTimeField(auto_now_add=True)
    # coordinates = models.PointField(geography=True, blank=True, null=True) 
    
    agent = models.ForeignKey("agents.Agent", on_delete=models.CASCADE, related_name="properties")
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title