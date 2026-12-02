
from django.db import models
from django.core.validators import (
    MinValueValidator,
    MaxValueValidator
)

from departments.models import Department

from StudentManagementProject.validators import (
    validate_phone_number,
    validate_not_future,
    validate_minimum_age
)


class Student(models.Model):

    class Gender(models.TextChoices):
        MALE = "Male", "Male"
        FEMALE = "Female", "Female"
        OTHER = "Other", "Other"

    class Status(models.TextChoices):
        ACTIVE = "Active", "Active"
        INACTIVE = "Inactive", "Inactive"
        GRADUATED = "Graduated", "Graduated"

    roll_number = models.CharField(
        max_length=20,
        unique=True
    )

    first_name = models.CharField(
        max_length=50
    )

    last_name = models.CharField(
        max_length=50
    )

    email = models.EmailField(
        unique=True
    )

    phone_number = models.CharField(
        max_length=10,
        validators=[validate_phone_number]
    )

    date_of_birth = models.DateField(
        validators=[
            validate_not_future,
            validate_minimum_age
        ]
    )

    gender = models.CharField(
        max_length=10,
        choices=Gender.choices
    )

    address = models.TextField()

    admission_date = models.DateField(
        validators=[validate_not_future]
    )

    course_name = models.CharField(
        max_length=100
    )

    percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100)
        ]
    )

    student_status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.ACTIVE
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="students"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["roll_number"]

        constraints = [
            models.CheckConstraint(
                condition=models.Q(
                    percentage__gte=0,
                    percentage__lte=100
                ),
                name="valid_student_percentage"
            ),
            models.CheckConstraint(
                condition=models.Q(
                    gender__in=["Male", "Female", "Other"]
                ),
                name="valid_student_gender"
            ),
            models.CheckConstraint(
                condition=models.Q(
                    student_status__in=[
                        "Active",
                        "Inactive",
                        "Graduated"
                    ]
                ),
                name="valid_student_status"
            )
        ]

    def __str__(self):
        return (
            f"{self.roll_number} - "
            f"{self.first_name} {self.last_name}"
        )
