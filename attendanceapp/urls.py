from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('', views.home_view, name='home'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
    
    # Dashboard
    path('dashboard/', views.dashboard_view, name='dashboard'),
    
    # Student URLs
    path('student/dashboard/', views.student_dashboard_view, name='student_dashboard'),
    path('student/profile/complete/', views.complete_student_profile_view, name='complete_student_profile'),
    path('student/qr/<int:session_id>/', views.student_qr_code_view, name='student_qr_code'),
    
    # Teacher URLs
    path('teacher/dashboard/', views.teacher_dashboard_view, name='teacher_dashboard'),
    path('teacher/profile/complete/', views.complete_teacher_profile_view, name='complete_teacher_profile'),
    path('teacher/instruction/add/', views.add_instruction_view, name='add_instruction'),
    path('teacher/schedule/add/', views.add_class_schedule_view, name='add_schedule'),
    path('teacher/session/create/', views.create_attendance_session_view, name='create_session'),
    
    # Admin URLs
    path('admin/dashboard/', views.admin_dashboard_view, name='admin_dashboard'),
    path('admin/course/add/', views.add_course_view, name='add_course'),
    path('admin/student/add/', views.add_student_admin_view, name='admin_add_student'),
    path('admin/student/enroll/', views.enroll_student_view, name='enroll_student'),
    
    # Attendance
    path('attendance/mark/<int:session_id>/', views.mark_attendance_view, name='mark_attendance'),
]
