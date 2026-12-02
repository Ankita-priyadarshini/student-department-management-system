from django.db.models import Count

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from departments.models import Department
from students.models import Student


@api_view(["GET"])
def dashboard_summary(request):

    department_counts = Department.objects.annotate(
        student_count=Count("students")
    ).values(
        "id",
        "department_name",
        "department_code",
        "student_count"
    ).order_by("department_name")

    data = {
        "total_departments": Department.objects.count(),

        "active_departments": Department.objects.filter(
            is_active=True
        ).count(),

        "inactive_departments": Department.objects.filter(
            is_active=False
        ).count(),

        "total_students": Student.objects.count(),

        "active_students": Student.objects.filter(
            student_status=Student.Status.ACTIVE
        ).count(),

        "inactive_students": Student.objects.filter(
            student_status=Student.Status.INACTIVE
        ).count(),

        "graduated_students": Student.objects.filter(
            student_status=Student.Status.GRADUATED
        ).count(),

        "department_wise_students": list(department_counts)
    }

    return Response(
        data,
        status=status.HTTP_200_OK
    )