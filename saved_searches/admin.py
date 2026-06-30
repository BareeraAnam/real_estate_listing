from django.contrib import admin

# Register your models here.
from .models import SavedSearch

@admin.register(
    SavedSearch
)
class SavedSearchAdmin(
    admin.ModelAdmin
):

    list_display = (
        "id",
        "user",
        "name",
        "created_at",
    )

    search_fields = (
        "name",
    )