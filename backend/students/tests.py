from datetime import date

from rest_framework.test import APITestCase

from departments.models import Department
from .models import Student


class StudentAPITests(APITestCase):

    def setUp(self):

        self.url = "/api/students/"

        self.department = Department.objects.create(
            department_name="Computer Science",
            department_code="CSE",
            hod_name="Dr. Sharma",
            email="cse@example.com",
            contact_number="9876543210",
            established_date=date(2000, 1, 1)
        )

        self.inactive_department = Department.objects.create(
            department_name="Mechanical",
            department_code="ME",
            hod_name="Dr. Verma",
            email="me@example.com",
            contact_number="9876543211",
            established_date=date(2000, 1, 1),
            is_active=False
        )

        self.data = {
            "roll_number": "st001",
            "first_name": "Rahul",
            "last_name": "Sharma",
            "email": "RAHUL@EXAMPLE.COM",
            "phone_number": "9876543210",
            "date_of_birth": "2005-05-10",
            "gender": "Male",
            "address": "Mumbai",
            "admission_date": "2026-07-01",
            "course_name": "B.Tech",
            "percentage": "85.50",
            "student_status": "Active",
            "department": self.department.id
        }

        response = self.client.post(
            self.url, self.data, format="json"
        )

        self.assertEqual(response.status_code, 201)

        self.student_id = response.data["id"]

        self.detail_url = (
            f"{self.url}{self.student_id}/"
        )

    def test_create_and_normalize_student(self):

        student = Student.objects.get(id=self.student_id)

        self.assertEqual(student.roll_number, "ST001")
        self.assertEqual(student.email, "rahul@example.com")

    def test_list_students(self):

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_retrieve_student(self):

        response = self.client.get(self.detail_url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["roll_number"], "ST001")
        self.assertEqual(response.data["department_code"], "CSE")

    def test_full_update_student(self):

        data = self.data.copy()
        data["first_name"] = "Aman"

        response = self.client.put(
            self.detail_url, data, format="json"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["first_name"], "Aman")

    def test_partial_update_student(self):

        response = self.client.patch(
            self.detail_url,
            {"phone_number": "9123456789"},
            format="json"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.data["phone_number"],
            "9123456789"
        )

    def test_delete_student(self):

        response = self.client.delete(self.detail_url)

        self.assertEqual(response.status_code, 204)

        self.assertFalse(
            Student.objects.filter(
                id=self.student_id
            ).exists()
        )

    def test_duplicate_student(self):

        response = self.client.post(
            self.url, self.data, format="json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("roll_number", response.data)
        self.assertIn("email", response.data)

    def test_invalid_student_fields(self):

        invalid_values = {
            "phone_number": "12345",
            "email": "invalid-email",
            "percentage": 105,
            "date_of_birth": "2020-01-01",
            "admission_date": "2099-01-01",
            "gender": "Invalid",
            "student_status": "Invalid",
            "department": 999999
        }

        for field, value in invalid_values.items():

            with self.subTest(field=field):

                response = self.client.patch(
                    self.detail_url,
                    {field: value},
                    format="json"
                )

                self.assertEqual(response.status_code, 400)
                self.assertIn(field, response.data)

    def test_missing_required_field(self):

        data = self.data.copy()
        data["roll_number"] = "ST002"
        data["email"] = "student2@example.com"

        del data["first_name"]

        response = self.client.post(
            self.url, data, format="json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("first_name", response.data)

    def test_inactive_department_admission(self):

        data = self.data.copy()
        data["roll_number"] = "ST002"
        data["email"] = "student2@example.com"
        data["department"] = self.inactive_department.id

        response = self.client.post(
            self.url, data, format="json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("department", response.data)

    def test_inactive_department_transfer(self):

        response = self.client.patch(
            self.detail_url,
            {"department": self.inactive_department.id},
            format="json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("department", response.data)

    def test_active_department_transfer(self):

        self.inactive_department.is_active = True
        self.inactive_department.save()

        response = self.client.patch(
            self.detail_url,
            {"department": self.inactive_department.id},
            format="json"
        )

        self.assertEqual(response.status_code, 200)

        self.assertEqual(
            response.data["department"],
            self.inactive_department.id
        )

    def test_update_after_department_deactivation(self):

        self.department.is_active = False
        self.department.save()

        response = self.client.patch(
            self.detail_url,
            {"phone_number": "9123456789"},
            format="json"
        )

        self.assertEqual(response.status_code, 200)

    def test_student_search(self):

        for keyword in ["Rahul", "Sharma", "ST001"]:

            with self.subTest(keyword=keyword):

                response = self.client.get(
                    self.url, {"search": keyword}
                )

                self.assertEqual(response.status_code, 200)
                self.assertEqual(len(response.data), 1)

        response = self.client.get(
            self.url, {"search": "Nonexistent"}
        )

        self.assertEqual(len(response.data), 0)

    def test_department_filter(self):

        response = self.client.get(
            self.url,
            {"department": self.department.id}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

        response = self.client.get(
            self.url,
            {"department": self.inactive_department.id}
        )

        self.assertEqual(len(response.data), 0)

    def test_status_filter(self):

        response = self.client.get(
            self.url, {"status": "Active"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

        response = self.client.get(
            self.url, {"status": "Graduated"}
        )

        self.assertEqual(len(response.data), 0)

    def test_student_not_found(self):

        response = self.client.get(
            f"{self.url}999999/"
        )

        self.assertEqual(response.status_code, 404)

    def test_dashboard_summary(self):

        response = self.client.get(
            "/api/dashboard/summary/"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["total_departments"], 2)
        self.assertEqual(response.data["total_students"], 1)
        self.assertEqual(response.data["active_students"], 1)
        self.assertEqual(response.data["inactive_students"], 0)
        self.assertEqual(response.data["graduated_students"], 0)

        self.client.patch(
            self.detail_url,
            {"student_status": "Graduated"},
            format="json"
        )

        response = self.client.get(
            "/api/dashboard/summary/"
        )

        self.assertEqual(response.data["active_students"], 0)
        self.assertEqual(response.data["graduated_students"], 1)

    def test_unsupported_method(self):

        response = self.client.post(
            "/api/dashboard/summary/",
            {},
            format="json"
        )

        self.assertEqual(response.status_code, 405)