import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'attendance_portal.settings')
django.setup()

from django.contrib.auth.models import User
from attendanceapp.models import UserRole, Student, Teacher, Course, ClassSchedule, Instruction
from django.utils import timezone
from datetime import timedelta

# Create superuser/admin
if not User.objects.filter(username='admin').exists():
    admin_user = User.objects.create_superuser('admin', 'admin@example.com', 'password123')
    UserRole.objects.create(user=admin_user, role='admin')
    print("✓ Admin user created: admin / password123")

# Create teacher
if not User.objects.filter(username='teacher').exists():
    teacher_user = User.objects.create_user(
        username='teacher',
        email='teacher@example.com',
        password='password123',
        first_name='John',
        last_name='Smith'
    )
    UserRole.objects.create(user=teacher_user, role='teacher')
    
    Teacher.objects.get_or_create(
        user=teacher_user,
        defaults={
            'employee_id': 'EMP001',
            'department': 'Computer Science',
            'specialization': 'Artificial Intelligence',
            'phone': '1234567890',
            'office_room': 'A-101'
        }
    )
    print("✓ Teacher user created: teacher / password123")

# Create student
if not User.objects.filter(username='student').exists():
    student_user = User.objects.create_user(
        username='student',
        email='student@example.com',
        password='password123',
        first_name='Jane',
        last_name='Doe'
    )
    UserRole.objects.create(user=student_user, role='student')
    
    Student.objects.get_or_create(
        user=student_user,
        defaults={
            'student_id': 'STU001',
            'enrollment_number': 'EN001',
            'phone': '9876543210',
            'date_of_birth': '2003-01-15',
            'address': '123 Main Street, City'
        }
    )
    print("✓ Student user created: student / password123")

# Create sample courses and schedule
teacher = User.objects.get(username='teacher').teacher_profile
student = User.objects.get(username='student').student_profile

if not Course.objects.exists():
    courses = [
        Course.objects.create(
            code='CS101',
            name='Introduction to Python Programming',
            description='Learn the basics of Python programming',
            credits=3,
            teacher=teacher,
            semester=1
        ),
        Course.objects.create(
            code='CS201',
            name='Data Structures and Algorithms',
            description='Understand fundamental data structures',
            credits=4,
            teacher=teacher,
            semester=2
        ),
    ]
    
    # Create class schedules
    ClassSchedule.objects.create(
        course=courses[0],
        day='Monday',
        start_time='09:00:00',
        end_time='10:30:00',
        room='A-201'
    )
    ClassSchedule.objects.create(
        course=courses[0],
        day='Wednesday',
        start_time='09:00:00',
        end_time='10:30:00',
        room='A-201'
    )
    ClassSchedule.objects.create(
        course=courses[0],
        day='Friday',
        start_time='09:00:00',
        end_time='10:30:00',
        room='A-201'
    )
    
    # Create instruction
    Instruction.objects.create(
        course=courses[0],
        teacher=teacher,
        title='Lab Assignment 1',
        description='Complete the first lab assignment',
        content='Create a Python program that calculates factorial using recursion. Submit your code with proper comments.'
    )
    
    print("✓ Sample courses and schedules created")

# Enroll student in courses
from attendanceapp.models import Enrollment
student_user = User.objects.get(username='student').student_profile
courses = Course.objects.all()
for course in courses:
    Enrollment.objects.get_or_create(
        student=student_user,
        course=course,
        defaults={'status': 'active'}
    )

print("✓ Student enrolled in courses")
print("\n✅ Setup completed successfully!")
print("\n Demo Credentials:")
print("   Admin:    username: admin, password: password123")
print("   Teacher:  username: teacher, password: password123")
print("   Student:  username: student, password: password123")
