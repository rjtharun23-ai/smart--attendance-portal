# 🎓 Attendance Portal - Web-Based Attendance System

A modern Django-based web application for managing student attendance with role-based access control. Students can mark attendance using QR codes, teachers can manage instructions and class schedules, and admins can manage the entire system.

## ✨ Features

### 👨‍🎓 Student Features
- View enrolled courses with detailed information
- Check class schedules
- Access teacher instructions and materials
- Generate and display personal QR code for attendance marking
- View attendance history

### 👨‍🏫 Teacher Features
- Manage and create courses
- Set up class schedules
- Post instructions and educational materials
- Create attendance sessions with unique QR codes
- Track student attendance

### ⚙️ Admin Features
- Add and manage students
- Add and manage teachers
- Create and manage courses
- Handle course enrollments
- View system statistics and reports
- Access Django admin panel

## 🛠️ Technology Stack

- **Backend:** Django 5.2.12
- **Database:** SQLite
- **Frontend:** Bootstrap 5
- **QR Code:** Python QRCode library
- **Image Processing:** Pillow

## 📋 Prerequisites

- Python 3.11+
- pip package manager
- Virtual environment (recommended)

## 🚀 Setup Instructions

### 1. Clone or Navigate to Project
```bash
cd e:/suji/attendance_portal
```

### 2. Activate Virtual Environment
The virtual environment is pre-configured. Activate it:
```bash
# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# Windows (CMD)
.venv\Scripts\activate.bat

# macOS/Linux
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

If `requirements.txt` doesn't exist, install packages manually:
```bash
pip install django==5.2.12 django-crispy-forms pillow qrcode
```

### 4. Run Migrations
```bash
python manage.py migrate
```

### 5. Create Demo Users (Optional)
The demo data has already been set up with:
- **Admin:** username: `admin`, password: `password123`
- **Teacher:** username: `teacher`, password: `password123`
- **Student:** username: `student`, password: `password123`

To reset and recreate demo data:
```bash
python setup_demo_data.py
```

### 6. Start Development Server
```bash
python manage.py runserver
```

The server will start at `http://localhost:8000`

## 🔐 Login Page

Navigate to `http://localhost:8000/login/` and choose your role:

### Demo Credentials:
| Role | Username | Password |
|------|----------|----------|
| Admin | admin | password123 |
| Teacher | teacher | password123 |
| Student | student | password123 |

## 📱 How to Use

### For Students:
1. Login with student credentials
2. View your enrolled courses in the dashboard
3. Check your class schedule
4. Read teacher instructions and materials
5. When an attendance session is active, click on the QR code link
6. Display your QR code to be scanned by the instructor

### For Teachers:
1. Login with teacher credentials
2. View your courses and schedules
3. Add new class schedules for your courses
4. Post instructions and educational materials
5. Create attendance sessions for your classes
6. Students can then mark attendance with their QR codes

### For Admins:
1. Login with admin credentials
2. Add new students to the system
3. Create new courses
4. Assign teachers to courses
5. Enroll students in courses
6. View system statistics

## 🗂️ Project Structure

```
attendance_portal/
│
├── manage.py                  # Django management script
├── db.sqlite3                 # Database file
├── requirements.txt           # Python dependencies
├── setup_demo_data.py        # Setup script for demo users
│
├── attendance_portal/         # Project settings
│   ├── settings.py           # Django settings
│   ├── urls.py               # Main URL configuration
│   └── wsgi.py               # WSGI application
│
├── attendanceapp/            # Main application
│   ├── models.py             # Database models
│   ├── views.py              # View logic
│   ├── forms.py              # Django forms
│   ├── urls.py               # App URL configuration
│   ├── admin.py              # Admin configuration
│   └── migrations/           # Database migrations
│
├── templates/                # HTML templates
│   ├── base.html             # Base template
│   ├── login.html            # Login page
│   ├── register.html         # Registration page
│   ├── student_dashboard.html
│   ├── teacher_dashboard.html
│   ├── admin_dashboard.html
│   └── ...other templates
│
└── media/                    # User uploads (QR codes, photos)
```

## 🗄️ Database Models

### Core Models:
- **UserRole** - Store user roles (student, teacher, admin)
- **Student** - Student profile information
- **Teacher** - Teacher profile information
- **Course** - Course information
- **ClassSchedule** - Class session scheduling
- **Instruction** - Teacher instructions and materials
- **Enrollment** - Student course enrollments
- **AttendanceSession** - Attendance marking sessions
- **QRCode** - Generated QR codes for attendance
- **Attendance** - Attendance records

## 🔄 Workflow

### Attendance Marking Process:
1. **Teacher** creates an attendance session for a specific course and date
2. **System** generates unique QR codes for each enrolled student
3. **Student** accesses their QR code from the dashboard
4. **Student** displays the QR code to the instructor
5. **System** automatically marks attendance when QR code is scanned
6. **Teacher** can view attendance records in the admin panel

## 🛡️ Security Features

- User authentication with Django's built-in system
- Role-based access control (RBAC)
- CSRF protection on forms
- Secure password hashing
- QR code expiration (1 hour by default)

## 📝 API Endpoints

**Authentication:**
- `GET/POST /login/` - User login
- `GET/POST /register/` - User registration
- `GET /logout/` - User logout

**Dashboard:**
- `GET /dashboard/` - Main dashboard (redirects based on role)
- `GET /student/dashboard/` - Student dashboard
- `GET /teacher/dashboard/` - Teacher dashboard
- `GET /admin/dashboard/` - Admin dashboard

**Student Features:**
- `GET /student/qr/<session_id>/` - Display QR code
- `GET /student/profile/complete/` - Complete student profile

**Teacher Features:**
- `POST /teacher/instruction/add/` - Add instruction
- `POST /teacher/schedule/add/` - Add class schedule
- `POST /teacher/session/create/` - Create attendance session

**Admin Features:**
- `POST /admin/student/add/` - Add student
- `POST /admin/course/add/` - Add course
- `POST /admin/student/enroll/` - Enroll student in course

**Attendance:**
- `POST /attendance/mark/<session_id>/` - Mark attendance (QR code)

## 🐛 Troubleshooting

**Issue:** "ModuleNotFoundError: No module named 'django'"
- **Solution:** Activate the virtual environment and run `pip install -r requirements.txt`

**Issue:** "No tables in the database"
- **Solution:** Run `python manage.py migrate`

**Issue:** Database locked error
- **Solution:** Delete `db.sqlite3` and rerun migrations: `python manage.py migrate`

**Issue:** QR code not displaying
- **Solution:** Make sure `Pillow` is installed: `pip install pillow`

## 📧 Support

For issues or questions, please check the logs in the terminal where the server is running.

## 📄 License

This project is open source and available for educational purposes.

---

**Happy Attendance Marking!** 🎉
