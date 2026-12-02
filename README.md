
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

The following rules will be enforced at the API serializer layer:

- Department codes and student roll numbers are normalized to uppercase.
- Email addresses are normalized to lowercase.
- Unnecessary leading and trailing whitespace is removed.
- Existing students may remain in a department after it is deactivated.
- New student admissions to inactive departments are prohibited.
- Student transfers to inactive departments are prohibited.
- Existing students in inactive departments may update their personal details or transfer to an active department.
- Graduated students are excluded from the active student count.