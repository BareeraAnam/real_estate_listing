from properties.models import Property


def search_properties(query):

    return Property.objects.filter(
        title__icontains=query
    )