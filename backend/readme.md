# StudentManagementProject

Django REST Framework backend for the Student and
Department Management System.

## Responsibilities

- Department and Student models.
- MySQL database connection and migrations.
- REST API endpoints.
- Serializers and business validations.
- Search, filtering and dashboard aggregation.
- Automated API tests.

## Setup

Activate a Python virtual environment and install dependencies:

    python -m pip install -r requirements.txt

Create the MySQL database student_management_db.

Copy the environment configuration template:

    cp .env.example .env

Configure the Django secret key and MySQL credentials in .env.

Apply migrations:

    python manage.py migrate

## Run

    python manage.py check
    python manage.py runserver 8000

API base URL:

    http://127.0.0.1:8000/api/

## Testing

    python manage.py test --verbosity=2

The backend uses MySQL exclusively.

Refer to the root README for detailed configuration,
API endpoints and testing instructions.