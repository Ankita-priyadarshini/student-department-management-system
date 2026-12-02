from django.db.models.deletion import ProtectedError

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Department
from .serializers import DepartmentSerializer
from students.serializers import StudentSerializer


class DepartmentViewSet(viewsets.ModelViewSet):

    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer

    search_fields = [
        "department_name",
        "department_code"
    ]

    filterset_fields = [
        "is_active"
    ]

    def destroy(self, request, pk=None):

        department = self.get_object()

        try:
            department.delete()

        except ProtectedError:
            return Response(
                {
                    "detail": "Cannot delete a department "
                              "with associated students."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )

    @action(detail=True, methods=["get"])
    def students(self, request, pk=None):

        department = self.get_object()

        students = department.students.all()

        serializer = StudentSerializer(
            students,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )