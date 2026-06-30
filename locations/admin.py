from django.contrib import admin

# Register your models here.
from .models import Location


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "city",
        "country",
        "latitude",
        "longitude",
    )

    search_fields = (
        "city",
        "country",
    )