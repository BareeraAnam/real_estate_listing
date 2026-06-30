from django.contrib import admin

# Register your models here.
from .models import SearchHistory

@admin.register(
    SearchHistory
)
class SearchHistoryAdmin(
    admin.ModelAdmin
):

    list_display = (
        "id",
        "user",
        "query",
        "created_at",
    )

    search_fields = (
        "query",
    )