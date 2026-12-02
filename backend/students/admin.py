from django.contrib import admin
from .models import Student


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        "roll_number",
        "first_name",
        "last_name",
        "department",
        "course_name",
        "percentage",
        "student_status"
    )

    search_fields = (
        "roll_number",
        "first_name",
        "last_name"
    )

    list_filter = (
        "department",
        "student_status",
        "gender"
    )

    readonly_fields = (
        "created_at",
        "updated_at"
    )