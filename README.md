## Project Architecture

The application consists of two independent Django projects:

- StudentManagementProject: Backend REST API with Django REST
  Framework, business validations, Django ORM and MySQL.
- StudentManagementClient: Browser-facing Django project serving
  HTML templates, external CSS and JavaScript.

The client communicates with the backend exclusively through
the JavaScript Fetch API. It does not define application models
or connect directly to MySQL.

## Project Structure

    student-department-management-system/
    |-- backend/
    |   |-- StudentManagementProject/
    |   |-- departments/
    |   |-- students/
    |   |-- manage.py
    |   |-- requirements.txt
    |   |-- README.md
    |   |-- .env.example
    |-- client/
    |   |-- StudentManagementClient/
    |   |-- frontend/
    |   |-- templates/
    |   |-- static/
    |   |   |-- css/
    |   |   |-- js/
    |   |-- manage.py
    |   |-- requirements.txt
    |   |-- README.md
    |-- postman/
    |-- screenshots/
    |-- requirements.txt
    |-- .gitignore
    |-- README.md

## Technology Stack

- Python 3.10.13
- Django 5.2.20
- Django REST Framework
- MySQL 8.0.32
- PyMySQL
- Django Filter
- Django CORS Headers
- Python Dotenv
- HTML5
- CSS3
- JavaScript Fetch API
- Git and GitHub

## Environment Compatibility

The assignment specifies Django 6.x. However, the provided
VM uses Python 3.10.13, whereas Django 6.x requires Python
3.12 or later.

Django 5.2 LTS is therefore used to maintain compatibility
with the available Python environment.

PyMySQL is used as the MySQL database adapter because the
native mysqlclient build dependencies are unavailable in
the provided VM.

MySQL remains the sole application database. SQLite is not used.

## Installation and Setup

### 1. Clone the Repository

    git clone https://github.com/Ankita-priyadarshini/student-department-management-system.git
    cd student-department-management-system

### 2. Create and Activate a Virtual Environment

    python -m venv venv
    source venv/bin/activate

### 3. Install Dependencies

    python -m pip install -r requirements.txt

### 4. Create the MySQL Database

Log in to MySQL using an authorized account:

    mysql -u root -p

Execute:

    CREATE DATABASE IF NOT EXISTS student_management_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

    EXIT;

### 5. Configure Backend Environment Variables

    cd backend
    cp .env.example .env

Generate a Django secret key:

    python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

Update the local .env file with the generated secret key
and valid MySQL connection credentials.

Required environment variables:

- DJANGO_SECRET_KEY
- DJANGO_DEBUG
- DJANGO_ALLOWED_HOSTS
- DB_NAME
- DB_USER
- DB_PASSWORD
- DB_HOST
- DB_PORT

Actual credentials must not be committed to Git.

### 6. Apply Database Migrations

    python manage.py migrate
    python manage.py check

Migration files are included in the repository.

## Running the Application

Run the backend and client in separate terminals.

### Terminal 1: Backend

From the repository root:

    source venv/bin/activate
    cd backend
    python manage.py runserver 8000

Backend API:

    http://127.0.0.1:8000/api/

### Terminal 2: Client

From the repository root:

    source venv/bin/activate
    cd client
    python manage.py runserver 8001

Client application:

    http://127.0.0.1:8001/

The client does not require database migrations.

The API base URL is configurable through the API_BASE_URL
environment variable and defaults to:

    http://127.0.0.1:8000/api

CORS is configured to allow the local client origin.

## Client Features

### Dashboard

- Dynamic department and student statistics.
- Active, inactive and graduated student counts.
- Department-wise student counts.
- Navigation and quick actions.

### Department Management

- Create, list, view, edit and delete departments.
- Search by department name or code.
- Filter active and inactive departments.
- Display associated student counts.
- View students belonging to a department.
- Prevent deletion of departments containing students.

### Student Management

- Register, list, view, edit and delete students.
- Search by student name or roll number.
- Filter by department and student status.
- Dynamically populated department dropdowns.
- Transfer students to active departments.
- Partial student status updates.
- Distinct Active, Inactive and Graduated status badges.

### User Interface

- Responsive navy, blue and teal design.
- Reusable Django templates.
- External CSS and JavaScript.
- Accessible form labels and keyboard focus states.
- Client-side and backend validation feedback.
- Loading, empty, success and error states.
- Delete confirmation prompts.
- Safe rendering of user-provided data.

## Client-to-API Integration

All application data is retrieved and modified using the
JavaScript Fetch API.

Supported HTTP methods:

- GET
- POST
- PUT
- PATCH
- DELETE

The client handles JSON responses, HTTP errors, network
failures and backend field validation messages.

## Automated Testing

The backend includes 34 automated Django REST Framework
API test methods covering CRUD, validation, searching,
filtering, department restrictions and dashboard statistics.

To execute the tests:

    cd backend
    python manage.py test --verbosity=2

All 34 automated tests passed in the development environment.

Django creates a separate MySQL test database to isolate
automated test data from the application database.

## Browser-Based End-to-End Testing

The following workflows were verified through the client:

- Department creation, retrieval, editing and deletion.
- Student registration, retrieval, editing and deletion.
- Department and student search.
- Department and student status filtering.
- Student department transfer.
- Student status updates.
- Dynamic dashboard statistics.
- Duplicate field validation.
- Protected department deletion.
- Responsive layout.

## Postman API Testing

A reusable Postman collection is included at:

    postman/student_department.postman_collection.json

The collection covers successful and failure scenarios
for CRUD operations, validation, search, filtering,
department restrictions and dashboard statistics.

### Running the Collection

1. Start the backend on port 8000.
2. Import the collection JSON into Postman.
3. Use an agent capable of accessing the local backend.
4. Open Collection Runner.
5. Run one iteration in the original request order.
6. Verify the response assertions.

### Testing Environment Limitation

Postman collection execution could not be completed because
the Desktop Agent was unavailable in the provided VM.

Backend functionality was verified through automated DRF
API tests and browser-based end-to-end testing.

The Postman collection is provided for independent execution.

## Git Workflow

- main: Initial setup and final integrated submission.
- development: Incremental application development.
- Meaningful commits for implementation milestones.
- Final merge from development into main.

## Security and Configuration

- Database credentials are stored in an ignored .env file.
- An .env.example file documents required configuration.
- Virtual environments and Python cache files are excluded.
- Database integrity is enforced through model constraints
  and backend validation.
- The application is configured for local development.
- Production authentication and deployment hardening are
  outside the scope of this assignment.