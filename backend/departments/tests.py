from datetime import date

from rest_framework.test import APITestCase

from .models import Department
from students.models import Student


class DepartmentAPITests(APITestCase):

    def setUp(self):

        self.url = "/api/departments/"

        self.data = {
            "department_name": "Computer Science",
            "department_code": "cse",
            "description": "Computer Science Department",
            "hod_name": "Dr. Sharma",
            "email": "CSE@EXAMPLE.COM",
            "contact_number": "0987654321",
            "established_date": "2000-01-01",
            "is_active": True
        }

        self.department = Department.objects.create(
            department_name="Electronics",
            department_code="ECE",
            hod_name="Dr. Verma",
            email="ece@example.com",
            contact_number="9876543210",
            established_date=date(2000, 1, 1)
        )

        self.detail_url = (
            f"{self.url}{self.department.id}/"
        )

    def test_create_department(self):

        response = self.client.post(
            self.url, self.data, format="json"
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["department_code"], "CSE")
        self.assertEqual(response.data["email"], "cse@example.com")

    def test_list_departments(self):

        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_retrieve_department(self):

        response = self.client.get(self.detail_url)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["department_code"], "ECE")

    def test_full_update_department(self):

        response = self.client.put(
            self.detail_url, self.data, format="json"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["department_code"], "CSE")

    def test_partial_update_department(self):

        response = self.client.patch(
            self.detail_url,
            {"hod_name": "Dr. Singh"},
            format="json"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["hod_name"], "Dr. Singh")

    def test_delete_department(self):

        response = self.client.delete(self.detail_url)

        self.assertEqual(response.status_code, 204)
        self.assertFalse(
            Department.objects.filter(
                id=self.department.id
            ).exists()
        )

    def test_duplicate_department(self):

        data = self.data.copy()
        data["department_code"] = "ECE"

        response = self.client.post(
            self.url, data, format="json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("department_code", response.data)

    def test_invalid_contact_number(self):

        data = self.data.copy()
        data["contact_number"] = "12345"

        response = self.client.post(
            self.url, data, format="json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("contact_number", response.data)

    def test_invalid_email(self):

        data = self.data.copy()
        data["email"] = "invalid-email"

        response = self.client.post(
            self.url, data, format="json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("email", response.data)

    def test_future_established_date(self):

        data = self.data.copy()
        data["established_date"] = "2099-01-01"

        response = self.client.post(
            self.url, data, format="json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("established_date", response.data)

    def test_missing_required_field(self):

        data = self.data.copy()
        del data["department_name"]

        response = self.client.post(
            self.url, data, format="json"
        )

        self.assertEqual(response.status_code, 400)
        self.assertIn("department_name", response.data)

    def test_department_search(self):

        response = self.client.get(
            self.url, {"search": "ECE"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

        response = self.client.get(
            self.url, {"search": "Nonexistent"}
        )

        self.assertEqual(len(response.data), 0)

    def test_active_department_filter(self):

        self.department.is_active = False
        self.department.save()

        response = self.client.get(
            self.url, {"is_active": "true"}
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 0)

        response = self.client.get(
            self.url, {"is_active": "false"}
        )

        self.assertEqual(len(response.data), 1)

    def test_department_not_found(self):

        response = self.client.get(
            f"{self.url}999999/"
        )

        self.assertEqual(response.status_code, 404)

    def test_department_with_students(self):

        Student.objects.create(
            roll_number="ST001",
            first_name="Rahul",
            last_name="Sharma",
            email="rahul@example.com",
            phone_number="9876543210",
            date_of_birth=date(2005, 5, 10),
            gender="Male",
            address="Mumbai",
            admission_date=date(2026, 7, 1),
            course_name="B.Tech",
            percentage=85,
            department=self.department
        )

        response = self.client.get(self.detail_url)

        self.assertEqual(response.data["student_count"], 1)

        response = self.client.get(
            f"{self.detail_url}students/"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

        response = self.client.delete(self.detail_url)

        self.assertEqual(response.status_code, 400)

        self.assertTrue(
            Department.objects.filter(
                id=self.department.id
            ).exists()
        )