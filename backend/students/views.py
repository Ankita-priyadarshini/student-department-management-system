import django_filters

from rest_framework import viewsets

from .models import Student
from .serializers import StudentSerializer


class StudentFilter(django_filters.FilterSet):

    status = django_filters.ChoiceFilter(
        field_name="student_status",
        choices=Student.Status.choices
    )

    class Meta:
        model = Student

        fields = [
            "department",
            "status"
        ]


class StudentViewSet(viewsets.ModelViewSet):

    queryset = Student.objects.select_related(
        "department"
    ).all()

    serializer_class = StudentSerializer

    filterset_class = StudentFilter

    search_fields = [
        "first_name",
        "last_name",
        "roll_number"
    ]