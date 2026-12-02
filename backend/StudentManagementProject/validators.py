
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.utils import timezone


validate_phone_number = RegexValidator(
    regex=r"\A[0-9]{10}\Z",
    message="Phone number must contain exactly 10 digits."
)


def validate_not_future(value):
    if value > timezone.localdate():
        raise ValidationError(
            "Date cannot be in the future."
        )


def validate_minimum_age(value):
    today = timezone.localdate()

    age = today.year - value.year

    if (today.month, today.day) < (value.month, value.day):
        age -= 1

    if age < 16:
        raise ValidationError(
            "Student must be at least 16 years old."
        )
