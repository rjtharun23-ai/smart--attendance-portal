from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse, HttpResponse
from django.utils import timezone
from datetime import timedelta
import uuid

from .models import (
    UserRole, Student, Teacher, Course, ClassSchedule, 
    Instruction, Enrollment, AttendanceSession, QRCode, Attendance
)
from .forms import (
    UserLoginForm, UserRegisterForm, StudentForm, TeacherForm, 
    CourseForm, ClassScheduleForm, InstructionForm, AttendanceSessionForm
)


def check_role(user, role):
    """Check if user has a specific role"""
    try:
        return user.role.role == role
    except UserRole.DoesNotExist:
        return False


def is_student(user):
    return check_role(user, 'student')


def is_teacher(user):
    return check_role(user, 'teacher')


def is_admin(user):
    return check_role(user, 'admin')


# ==================== AUTHENTICATION VIEWS ====================

def login_view(request):
    """Handle user login"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                login(request, user)
                return redirect('dashboard')
            else:
                form.add_error(None, 'Invalid username or password')
    else:
        form = UserLoginForm()
    
    return render(request, 'login.html', {'form': form})


def logout_view(request):
    """Handle user logout"""
    logout(request)
    return redirect('login')


def register_view(request):
    """Handle user registration"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Create UserRole for the new user (default to student)
            UserRole.objects.create(user=user, role='student')
            login(request, user)
            return redirect('complete_student_profile')
    else:
        form = UserRegisterForm()
    
    return render(request, 'register.html', {'form': form})


# ==================== DASHBOARD VIEWS ====================

@login_required(login_url='login')
def dashboard_view(request):
    """Main dashboard - routes to appropriate dashboard based on role"""
    try:
        user_role = request.user.role.role
    except UserRole.DoesNotExist:
        return redirect('logout')
    
    if user_role == 'student':
        return redirect('student_dashboard')
    elif user_role == 'teacher':
        return redirect('teacher_dashboard')
    elif user_role == 'admin':
        return redirect('admin_dashboard')
    
    return redirect('login')


@login_required(login_url='login')
def student_dashboard_view(request):
    """Student dashboard - shows QR codes, schedule, and instructions"""
    if not is_student(request.user):
        return redirect('dashboard')
    
    try:
        student = request.user.student_profile
    except Student.DoesNotExist:
        return redirect('complete_student_profile')
    
    # Get enrolled courses
    enrollments = Enrollment.objects.filter(student=student, status='active')
    courses = [e.course for e in enrollments]
    
    # Get upcoming class schedules
    schedules = ClassSchedule.objects.filter(course__in=courses).order_by('day')
    
    # Get teacher instructions for enrolled courses
    instructions = Instruction.objects.filter(course__in=courses).order_by('-created_at')
    
    # Get active attendance sessions for enrolled courses
    active_sessions = AttendanceSession.objects.filter(course__in=courses, is_active=True).order_by('-date', '-start_time')
    
    # Get QR codes for active sessions
    qr_codes = QRCode.objects.filter(student=student, session__in=active_sessions)
    
    context = {
        'student': student,
        'enrollments': enrollments,
        'schedules': schedules,
        'instructions': instructions,
        'courses': courses,
        'active_sessions': active_sessions,
        'qr_codes': qr_codes,
    }
    
    return render(request, 'student_dashboard.html', context)


@login_required(login_url='login')
def student_qr_code_view(request, session_id):
    """Display QR code for student to mark attendance"""
    if not is_student(request.user):
        return redirect('dashboard')
    
    try:
        student = request.user.student_profile
    except Student.DoesNotExist:
        return redirect('complete_student_profile')
    
    session = get_object_or_404(AttendanceSession, id=session_id, is_active=True)
    
    # Check if student is enrolled in the course
    enrollment = get_object_or_404(
        Enrollment, 
        student=student, 
        course=session.course, 
        status='active'
    )
    
    # Build QR code URL with proper domain
    domain = request.build_absolute_uri('/').rstrip('/')
    qr_url = f"{domain}/attendance/mark/{session.id}/"
    
    # Get or create QR code for this session
    qr_code, created = QRCode.objects.get_or_create(
        student=student,
        session=session,
        defaults={
            'qr_data': qr_url,
            'expires_at': timezone.now() + timedelta(hours=1)
        }
    )
    
    if created or not qr_code.qr_code:
        qr_code.generate_qr_code()
    
    context = {
        'session': session,
        'qr_code': qr_code,
        'student': student,
    }
    
    return render(request, 'student_qr_code.html', context)


@login_required(login_url='login')
def complete_student_profile_view(request):
    """Complete student profile after registration"""
    if not is_student(request.user):
        return redirect('dashboard')
    
    try:
        student = request.user.student_profile
        return redirect('student_dashboard')
    except Student.DoesNotExist:
        pass
    
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            student = form.save(commit=False)
            student.user = request.user
            student.save()
            return redirect('student_dashboard')
    else:
        form = StudentForm()
    
    return render(request, 'complete_profile.html', {'form': form})


# ==================== TEACHER VIEWS ====================

@login_required(login_url='login')
def teacher_dashboard_view(request):
    """Teacher dashboard - manage courses, schedule, instructions"""
    if not is_teacher(request.user):
        return redirect('dashboard')
    
    try:
        teacher = request.user.teacher_profile
    except Teacher.DoesNotExist:
        return redirect('complete_teacher_profile')
    
    courses = Course.objects.filter(teacher=teacher)
    schedules = ClassSchedule.objects.filter(course__in=courses)
    instructions = Instruction.objects.filter(teacher=teacher).order_by('-created_at')
    
    context = {
        'teacher': teacher,
        'courses': courses,
        'schedules': schedules,
        'instructions': instructions,
    }
    
    return render(request, 'teacher_dashboard.html', context)


@login_required(login_url='login')
def complete_teacher_profile_view(request):
    """Complete teacher profile after registration"""
    if not is_teacher(request.user):
        return redirect('dashboard')
    
    try:
        teacher = request.user.teacher_profile
        return redirect('teacher_dashboard')
    except Teacher.DoesNotExist:
        pass
    
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            teacher = form.save(commit=False)
            teacher.user = request.user
            teacher.save()
            return redirect('teacher_dashboard')
    else:
        form = TeacherForm()
    
    return render(request, 'complete_profile.html', {'form': form, 'profile_type': 'teacher'})


@login_required(login_url='login')
def add_instruction_view(request):
    """Add instruction for a course"""
    if not is_teacher(request.user):
        return redirect('dashboard')
    
    try:
        teacher = request.user.teacher_profile
    except Teacher.DoesNotExist:
        return redirect('complete_teacher_profile')
    
    if request.method == 'POST':
        form = InstructionForm(request.POST, request.FILES)
        if form.is_valid():
            instruction = form.save(commit=False)
            instruction.teacher = teacher
            instruction.save()
            return redirect('teacher_dashboard')
    else:
        form = InstructionForm()
        form.fields['course'].queryset = Course.objects.filter(teacher=teacher)
    
    return render(request, 'add_instruction.html', {'form': form})


@login_required(login_url='login')
def add_class_schedule_view(request):
    """Add class schedule"""
    if not is_teacher(request.user):
        return redirect('dashboard')
    
    try:
        teacher = request.user.teacher_profile
    except Teacher.DoesNotExist:
        return redirect('complete_teacher_profile')
    
    if request.method == 'POST':
        form = ClassScheduleForm(request.POST)
        if form.is_valid():
            schedule = form.save()
            return redirect('teacher_dashboard')
    else:
        form = ClassScheduleForm()
        form.fields['course'].queryset = Course.objects.filter(teacher=teacher)
    
    return render(request, 'add_schedule.html', {'form': form})


@login_required(login_url='login')
def create_attendance_session_view(request):
    """Create attendance session for marking attendance"""
    if not is_teacher(request.user):
        return redirect('dashboard')
    
    try:
        teacher = request.user.teacher_profile
    except Teacher.DoesNotExist:
        return redirect('complete_teacher_profile')
    
    if request.method == 'POST':
        form = AttendanceSessionForm(request.POST)
        if form.is_valid():
            session = form.save()
            return redirect('teacher_dashboard')
    else:
        form = AttendanceSessionForm()
        form.fields['course'].queryset = Course.objects.filter(teacher=teacher)
    
    return render(request, 'create_session.html', {'form': form})


# ==================== ADMIN VIEWS ====================

@login_required(login_url='login')
def admin_dashboard_view(request):
    """Admin dashboard - manage students, teachers, courses"""
    if not is_admin(request.user):
        return redirect('dashboard')
    
    students = Student.objects.all()
    teachers = Teacher.objects.all()
    courses = Course.objects.all()
    enrollments = Enrollment.objects.all()
    
    context = {
        'students_count': students.count(),
        'teachers_count': teachers.count(),
        'courses_count': courses.count(),
        'enrollments_count': enrollments.count(),
        'students': students[:10],
        'teachers': teachers,
        'courses': courses,
    }
    
    return render(request, 'admin_dashboard.html', context)


@login_required(login_url='login')
def add_course_view(request):
    """Add a new course"""
    if not is_admin(request.user):
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save()
            return redirect('admin_dashboard')
    else:
        form = CourseForm()
        form.fields['teacher'].queryset = Teacher.objects.all()
    
    return render(request, 'add_course.html', {'form': form})


@login_required(login_url='login')
def add_student_admin_view(request):
    """Admin add student"""
    if not is_admin(request.user):
        return redirect('dashboard')
    
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        student_form = StudentForm(request.POST, request.FILES)
        
        if user_form.is_valid() and student_form.is_valid():
            user = user_form.save()
            UserRole.objects.create(user=user, role='student')
            student = student_form.save(commit=False)
            student.user = user
            student.save()
            return redirect('admin_dashboard')
    else:
        user_form = UserRegisterForm()
        student_form = StudentForm()
    
    return render(request, 'admin_add_student.html', {
        'user_form': user_form,
        'student_form': student_form
    })


@login_required(login_url='login')
def enroll_student_view(request):
    """Enroll student in a course"""
    if not is_admin(request.user):
        return redirect('dashboard')
    
    if request.method == 'POST':
        student_id = request.POST.get('student')
        course_id = request.POST.get('course')
        
        student = get_object_or_404(Student, id=student_id)
        course = get_object_or_404(Course, id=course_id)
        
        enrollment, created = Enrollment.objects.get_or_create(
            student=student,
            course=course,
            defaults={'status': 'active'}
        )
        
        return redirect('admin_dashboard')
    
    students = Student.objects.all()
    courses = Course.objects.all()
    
    return render(request, 'enroll_student.html', {
        'students': students,
        'courses': courses
    })


# ==================== ATTENDANCE VIEWS ====================

@login_required(login_url='login')
def mark_attendance_view(request, session_id):
    """Mark attendance using QR code"""
    session = get_object_or_404(AttendanceSession, id=session_id, is_active=True)
    
    if request.method == 'POST':
        qr_data = request.POST.get('qr_data')
        
        try:
            qr_code = QRCode.objects.get(qr_data=qr_data, session=session)
            
            if qr_code.expires_at > timezone.now():
                attendance, created = Attendance.objects.get_or_create(
                    student=qr_code.student,
                    session=session,
                    defaults={
                        'qr_code': qr_code,
                        'status': 'present'
                    }
                )
                qr_code.is_used = True
                qr_code.save()
                
                return JsonResponse({'success': True, 'message': 'Attendance marked successfully'})
            else:
                return JsonResponse({'success': False, 'message': 'QR code expired'})
        except QRCode.DoesNotExist:
            return JsonResponse({'success': False, 'message': 'Invalid QR code'})
    
    return render(request, 'mark_attendance.html', {'session': session})


def home_view(request):
    """Home page"""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return redirect('login')

