from rest_framework import serializers
from .models import Student


class StudentSerializer(serializers.ModelSerializer):

    department_name = serializers.CharField(
        source="department.department_name",
        read_only=True
    )

    department_code = serializers.CharField(
        source="department.department_code",
        read_only=True
    )

    class Meta:
        model = Student

        fields = [
            "id",
            "roll_number",
            "first_name",
            "last_name",
            "email",
            "phone_number",
            "date_of_birth",
            "gender",
            "address",
            "admission_date",
            "course_name",
            "percentage",
            "student_status",
            "department",
            "department_name",
            "department_code",
            "created_at",
            "updated_at"
        ]

        read_only_fields = [
            "id",
            "department_name",
            "department_code",
            "created_at",
            "updated_at"
        ]

    def validate_roll_number(self, value):
        return value.strip().upper()

    def validate_first_name(self, value):
        return value.strip()

    def validate_last_name(self, value):
        return value.strip()

    def validate_email(self, value):
        return value.strip().lower()

    def validate_course_name(self, value):
        return value.strip()

    def validate(self, data):

        department = data.get("department")

        if department is not None:

            if self.instance is None:

                if not department.is_active:
                    raise serializers.ValidationError({
                        "department":
                        "New students cannot be admitted "
                        "to an inactive department."
                    })

            elif department.id != self.instance.department_id:

                if not department.is_active:
                    raise serializers.ValidationError({
                        "department":
                        "Students cannot be transferred "
                        "to an inactive department."
                    })

        return data