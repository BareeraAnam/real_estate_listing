from django.contrib import admin

# Register your models here.
from .models import Media


@admin.register(Media)
class MediaAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "property",
        "media_type",
        "uploaded_at",
    )

    list_filter = (
        "media_type",
    )

    search_fields = (
        "title",
    )