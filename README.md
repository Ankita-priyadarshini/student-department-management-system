
# Student & Department Management System

An education administration portal for managing departments,
student registration, student records, department transfers,
search, filtering and dashboard statistics.

## Architecture

The application consists of two independent Django projects:

- StudentManagementProject: REST API backend with MySQL persistence.
- StudentManagementClient: Frontend using Django templates,
  HTML, CSS and JavaScript Fetch API.

The frontend communicates with the backend exclusively
through REST APIs.

## Technology Stack

- Python 3.10.13
- Django 5.2 LTS
- Django REST Framework
- MySQL 8.0
- HTML5
- CSS3
- JavaScript
- Postman
- Git

## Environment Compatibility

The provided training VM uses Python 3.10.13.
Django 5.2 LTS is used because Django 6.x requires
Python 3.12 or later.

## Development Status

Project initialization in progress.

## Data Model and Business Rules

### Department and Student Relationship

- Django-generated primary keys are used for both models.
- A department can have multiple students.
- Each student must belong to exactly one department.
- Department deletion is restricted when associated students exist.
- Phone numbers are stored as strings to preserve leading zeroes.

### Department Validations

- Department name, department code and email must be unique.
- Email must follow a valid email format.
- Contact number must contain exactly 10 digits.
- Established date cannot be in the future.
- Departments are active by default.

### Student Validations

- Roll number and email must be unique.
- Email must follow a valid email format.
- Phone number must contain exactly 10 digits.
- Students must be at least 16 years old.
- Date of birth and admission date cannot be in the future.
- Percentage must be between 0 and 100, inclusive.
- Gender and student status must belong to the defined choices.

### Database Constraints

- Primary key constraints for both models.
- Unique constraints for department name, department code, department email, student roll number and student email.
- Foreign key constraint between Student and Department.
- Protected deletion of departments containing students.
- Check constraints for percentage, gender and student status.
- Automatic creation and update timestamps.

### Business Rule Decisions

The following rules are enforced at the API serializer layer:

- Department codes and student roll numbers are normalized to uppercase.
- Email addresses are normalized to lowercase.
- Unnecessary leading and trailing whitespace is removed.
- Existing students may remain in a department after it is deactivated.
- New student admissions to inactive departments are prohibited.
- Student transfers to inactive departments are prohibited.
- Existing students in inactive departments may update their personal details or transfer to an active department.
- Graduated students are excluded from the active student count.



## Serializer Layer

The backend uses Django REST Framework ModelSerializer classes
to validate incoming data and serialize model instances into
API-compatible representations.

### DepartmentSerializer

- Validates required fields, unique values, email format,
  contact number and established date.
- Normalizes department codes to uppercase.
- Normalizes email addresses to lowercase.
- Removes unnecessary leading and trailing whitespace.
- Exposes the dynamically calculated student_count field.
- Protects identifiers and timestamps from client modification.

### StudentSerializer

- Validates required fields, unique values, email format,
  phone number, dates, minimum age and percentage.
- Validates gender and student status choices.
- Normalizes roll numbers to uppercase and emails to lowercase.
- Validates the existence of the associated department.
- Prevents new admissions and transfers to inactive departments.
- Allows existing students in inactive departments to update
  their personal details.
- Supports full and partial updates.
- Exposes department name and department code as read-only fields.

### Serializer Testing

The serializers are tested through the Django shell for:

- Valid department and student creation.
- Duplicate department validation.
- Invalid contact number validation.
- Data normalization.
- Dynamic department student counts.
- Admission to inactive departments.
- Transfers to inactive departments.
- Partial student updates.
- Invalid percentage and minimum age.
- Nonexistent department references.
- Updates to students in deactivated departments.


## REST API Endpoints

The backend exposes REST APIs using Django REST Framework
ModelViewSets and DefaultRouter.

Backend base URL: http://127.0.0.1:8000/api/

### Department APIs

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /api/departments/ | List departments |
| POST | /api/departments/ | Create department |
| GET | /api/departments/{id}/ | Retrieve department |
| PUT | /api/departments/{id}/ | Update department |
| PATCH | /api/departments/{id}/ | Partially update department |
| DELETE | /api/departments/{id}/ | Delete department |
| GET | /api/departments/{id}/students/ | List associated students |

### Student APIs

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | /api/students/ | List students |
| POST | /api/students/ | Register student |
| GET | /api/students/{id}/ | Retrieve student |
| PUT | /api/students/{id}/ | Update student |
| PATCH | /api/students/{id}/ | Partially update student |
| DELETE | /api/students/{id}/ | Delete student |

### Dashboard API

GET /api/dashboard/summary/

Returns:

- Total departments
- Active and inactive departments
- Total students
- Active, inactive and graduated students
- Department-wise student counts

### Search and Filtering

- /api/departments/?search=CSE
- /api/departments/?is_active=true
- /api/students/?search=Rahul
- /api/students/?department=1
- /api/students/?status=Active
- /api/students/?department=1&status=Active

### HTTP Status Codes

| Status Code | Description |
| --- | --- |
| 200 | Successful retrieval or update |
| 201 | Resource created successfully |
| 204 | Resource deleted successfully |
| 400 | Invalid input or business rule violation |
| 404 | Resource not found |
| 405 | Unsupported HTTP method |

Departments containing associated students cannot be deleted.
The API returns HTTP 400 with a meaningful error message.

### Query Optimization

The student queryset uses select_related to retrieve associated
department information efficiently.

The dashboard uses database aggregation to calculate
department-wise student counts.

## Automated Backend Testing

The project includes automated API tests using Django REST
Framework APITestCase.

Test coverage includes:

- Department and student CRUD operations.
- Full and partial updates.
- Required and unique field validation.
- Email, phone number, date and percentage validation.
- Search and filtering.
- Protected department deletion.
- Active department eligibility.
- Student transfers.
- Dashboard statistics.
- HTTP response status codes.

To execute all automated tests, navigate to the backend
directory and run:

    python manage.py test --verbosity=2

Django uses a separate test database to isolate test data
from the application database.