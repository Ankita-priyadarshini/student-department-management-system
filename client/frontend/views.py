from django.conf import settings
from django.shortcuts import render


def render_page(request, template, page, record_id=None):

    context = {
        "api_base_url": settings.API_BASE_URL,
        "page": page,
        "record_id": record_id
    }

    return render(request, template, context)


def dashboard(request):
    return render_page(
        request, "dashboard.html", "dashboard"
    )


def department_list(request):
    return render_page(
        request, "departments.html", "departments"
    )


def department_add(request):
    return render_page(
        request, "department_form.html", "departments"
    )


def department_edit(request, pk):
    return render_page(
        request, "department_form.html", "departments", pk
    )


def department_detail(request, pk):
    return render_page(
        request, "detail.html", "departments", pk
    )


def student_list(request):
    return render_page(
        request, "students.html", "students"
    )


def student_add(request):
    return render_page(
        request, "student_form.html", "students"
    )


def student_edit(request, pk):
    return render_page(
        request, "student_form.html", "students", pk
    )


def student_detail(request, pk):
    return render_page(
        request, "detail.html", "students", pk
    )