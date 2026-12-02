from django.urls import path
from frontend import views


urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    path("departments/", views.department_list),
    path("departments/add/", views.department_add),
    path("departments/<int:pk>/", views.department_detail),
    path("departments/<int:pk>/edit/", views.department_edit),

    path("students/", views.student_list),
    path("students/add/", views.student_add),
    path("students/<int:pk>/", views.student_detail),
    path("students/<int:pk>/edit/", views.student_edit),
]