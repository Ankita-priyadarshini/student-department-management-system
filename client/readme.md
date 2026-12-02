# StudentManagementClient

Independent Django client for the Student and Department
Management System.

## Responsibilities

- Django page routing and template rendering.
- Dashboard, department and student management screens.
- External CSS and JavaScript.
- REST API integration through JavaScript Fetch API.

The client has no application models and does not connect
directly to MySQL.

## Setup

Activate a Python virtual environment and install dependencies:

    python -m pip install -r requirements.txt

Ensure the backend is running on port 8000.

## Run

    python manage.py check
    python manage.py runserver 8001

Client URL:

    http://127.0.0.1:8001/

## API Configuration

Default API base URL:

    http://127.0.0.1:8000/api

The API_BASE_URL environment variable can be used to
override the default configuration.

No database migrations are required for the client.