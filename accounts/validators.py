from django.core.exceptions import ValidationError


def validate_phone_number(value):

    if len(value) < 11:
        raise ValidationError(
            "Phone number too short"
        )

    return value