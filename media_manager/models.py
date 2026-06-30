from django.db import models

# Create your models here.
class Media(models.Model):

    MEDIA_TYPES = (
        ("image", "Image"),
        ("video", "Video"),
    )

    property = models.ForeignKey("properties.Property",on_delete=models.CASCADE,related_name="media")
    media_type = models.CharField(max_length=10,choices=MEDIA_TYPES)
    file = models.FileField(upload_to="property_media/")
    title = models.CharField(max_length=255,blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title or self.media_type