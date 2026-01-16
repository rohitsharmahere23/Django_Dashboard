from django.core.management.base import BaseCommand
from core.models import Student, Course


class Command(BaseCommand):
    help = 'Creates dummy data for students and courses'

    def handle(self, *args, **options):
        # Create dummy students
        students_data = [
            {'name': 'Alice Johnson', 'email': 'alice@example.com', 'age': 20},
            {'name': 'Bob Smith', 'email': 'bob@example.com', 'age': 22},
            {'name': 'Charlie Brown', 'email': 'charlie@example.com', 'age': 21},
            {'name': 'Diana Prince', 'email': 'diana@example.com', 'age': 23},
            {'name': 'Eve Adams', 'email': 'eve@example.com', 'age': 19},
        ]

        for student_data in students_data:
            student, created = Student.objects.get_or_create(
                email=student_data['email'],
                defaults=student_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created student: {student.name}'))
            else:
                self.stdout.write(self.style.WARNING(f'Student {student.name} already exists'))

        # Create dummy courses
        courses_data = [
            {'title': 'Introduction to Python', 'duration': '3 months', 'fee': 500},
            {'title': 'Web Development with Django', 'duration': '4 months', 'fee': 800},
            {'title': 'Data Science Fundamentals', 'duration': '5 months', 'fee': 1000},
            {'title': 'Machine Learning Basics', 'duration': '6 months', 'fee': 1200},
            {'title': 'Advanced JavaScript', 'duration': '3 months', 'fee': 600},
        ]

        for course_data in courses_data:
            course, created = Course.objects.get_or_create(
                title=course_data['title'],
                defaults=course_data
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f'Created course: {course.title}'))
            else:
                self.stdout.write(self.style.WARNING(f'Course {course.title} already exists'))

        self.stdout.write(self.style.SUCCESS('Dummy data creation completed.'))
