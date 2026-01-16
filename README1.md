# Django Student & Course Management System

A simple Django web application for managing students and courses with user authentication.

## Features

- **User Authentication**: Sign up, login, and logout functionality
- **Student Management**: View list of students
- **Course Management**: View list of available courses
- **Admin Interface**: Full Django admin access for CRUD operations
- **Dummy Data**: Management commands to populate test data

## Tech Stack

- **Backend**: Django 6.0
- **Database**: SQLite3
- **Python**: 3.x

## Project Structure

```
myproject/
├── manage.py
├── myproject/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── core/
│   ├── __init__.py
│   ├── models.py          # Student and Course models
│   ├── views.py           # All views (home, auth, students, courses)
│   ├── admin.py           # Admin registration
│   ├── apps.py
│   ├── tests.py
│   ├── management/
│   │   └── commands/
│   │       ├── create_dummy_admin.py
│   │       └── create_dummy_data.py
│   └── templates/
│       ├── home.html
│       └── core/
│           ├── login.html
│           ├── signup.html
│           ├── students.html
│           └── courses.html
└── db.sqlite3            # SQLite database
```



### Student
- `name` (CharField, max_length=100)
- `email` (EmailField, unique=True)
- `age` (IntegerField)

### Course
- `title` (CharField, max_length=100)
- `duration` (CharField, max_length=50)
- `fee` (IntegerField)

## URL Patterns

| URL | View | Description |
|-----|------|-------------|
| `/` | `home` | Home page |
| `/login/` | `login_view` | Login page |
| `/signup/` | `signup_view` | Signup page |
| `/logout/` | `logout_view` | Logout (redirects to home) |
| `/students/` | `student_list` | List of students (requires login) |
| `/courses/` | `course_list` | List of courses (requires login) |
| `/admin/` | Django Admin | Admin interface |

## Installation & Setup

### 1. Navigate to the project directory
```bash
cd myproject
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install django
```

### 4. Run migrations
```bash
python manage.py migrate
```

### 5. Create a superuser (optional)
```bash
python manage.py createsuperuser
```

## Management Commands

### Create Dummy Admin User
Creates a default admin user for testing:
```bash
python manage.py create_dummy_admin
```
Default credentials:
- Username: `admin`
- Password: `admin123`
- Email: `admin@example.com`

### Create Dummy Data
Populates the database with sample students and courses:
```bash
python manage.py create_dummy_data
```

## Running the Server

### Development Server
```bash
python manage.py runserver
```
Access the application at: http://127.0.0.1:8000

### Access Admin Interface
Access the admin panel at: http://127.0.0.1:8000/admin

## Usage

1. **Home Page**: Visit `/` to see the home page
2. **Sign Up**: Navigate to `/signup/` to create a new account
3. **Login**: Navigate to `/login/` to authenticate
4. **View Students**: After login, visit `/students/` to see all students
5. **View Courses**: After login, visit `/courses/` to see all courses

## Dummy Data Created

### Students
| Name | Email | Age |
|------|-------|-----|
| Alice Johnson | alice@example.com | 20 |
| Bob Smith | bob@example.com | 22 |
| Charlie Brown | charlie@example.com | 21 |
| Diana Prince | diana@example.com | 23 |
| Eve Adams | eve@example.com | 19 |

### Courses
| Title | Duration | Fee |
|-------|----------|-----|
| Introduction to Python | 3 months | $500 |
| Web Development with Django | 4 months | $800 |
| Data Science Fundamentals | 5 months | $1000 |
| Machine Learning Basics | 6 months | $1200 |
| Advanced JavaScript | 3 months | $600 |

