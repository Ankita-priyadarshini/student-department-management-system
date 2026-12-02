from rest_framework import serializers
from .models import Department


class DepartmentSerializer(serializers.ModelSerializer):

    student_count = serializers.IntegerField(
        source="students.count",
        read_only=True
    )

    class Meta:
        model = Department

        fields = [
            "id",
            "department_name",
            "department_code",
            "description",
            "hod_name",
            "email",
            "contact_number",
            "established_date",
            "is_active",
            "student_count",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "id",
            "student_count",
            "created_at",
            "updated_at"
        ]

    def validate_department_name(self, value):
        return value.strip()

    def validate_department_code(self, value):
        return value.strip().upper()

    def validate_hod_name(self, value):
        return value.strip()

    def validate_email(self, value):
        return value.strip().lower()