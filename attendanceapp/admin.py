from django.contrib import admin
from .models import (
    UserRole, Student, Teacher, Course, ClassSchedule,
    Instruction, Enrollment, AttendanceSession, QRCode, Attendance
)

@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ['user', 'role', 'created_at']
    list_filter = ['role', 'created_at']
    search_fields = ['user__username', 'user__email']

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['user', 'student_id', 'enrollment_number', 'phone']
    list_filter = ['created_at']
    search_fields = ['user__username', 'student_id', 'enrollment_number']

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['user', 'employee_id', 'department', 'specialization']
    list_filter = ['department', 'created_at']
    search_fields = ['user__username', 'employee_id']

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'teacher', 'semester', 'credits']
    list_filter = ['semester', 'created_at']
    search_fields = ['code', 'name']

@admin.register(ClassSchedule)
class ClassScheduleAdmin(admin.ModelAdmin):
    list_display = ['course', 'day', 'start_time', 'end_time', 'room']
    list_filter = ['day', 'created_at']
    search_fields = ['course__code', 'room']

@admin.register(Instruction)
class InstructionAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'teacher', 'created_at']
    list_filter = ['course', 'created_at']
    search_fields = ['title', 'course__code']

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'status', 'enrolled_at']
    list_filter = ['status', 'enrolled_at']
    search_fields = ['student__user__username', 'course__code']

@admin.register(AttendanceSession)
class AttendanceSessionAdmin(admin.ModelAdmin):
    list_display = ['course', 'date', 'session_code', 'is_active', 'created_at']
    list_filter = ['date', 'is_active', 'created_at']
    search_fields = ['course__code', 'session_code']

@admin.register(QRCode)
class QRCodeAdmin(admin.ModelAdmin):
    list_display = ['student', 'session', 'created_at', 'expires_at', 'is_used']
    list_filter = ['is_used', 'created_at', 'expires_at']
    search_fields = ['student__user__username', 'qr_data']

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'session', 'status', 'timestamp']
    list_filter = ['status', 'timestamp']
    search_fields = ['student__user__username', 'session__course__code']

