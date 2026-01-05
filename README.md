# Learning Management System (LMS) 📚

A comprehensive, modern Django-based Learning Management System with role-based access control for Admin, Teacher, and Student users. Built for educational institutions to streamline course management, assignment handling, and student progress tracking.

## 📋 Project Overview

The LMS Sonargaon is a fully-featured learning management platform designed to facilitate interaction between educators and students. It provides:

- **Secure Authentication**: Role-based user authentication with approval workflows
- **Course Management**: Teachers can create, organize, and manage courses with detailed structures
- **Assignment Workflow**: Complete assignment lifecycle from creation to submission and grading
- **Grade Tracking**: Comprehensive grading system with feedback and progress monitoring
- **File Management**: Secure file upload and download capabilities for assignments and submissions
- **User Profiles**: Detailed user profiles for all stakeholder types
- **Dashboard Analytics**: Role-specific dashboards with actionable insights

---

## 🆕 What's New (Latest Updates)

- ✅ Week-based course structure with progress tracking
- ✅ Enhanced assignment management with max marks tracking
- ✅ Improved database schema with optimized queries
- ✅ Better error handling and form validation
- ✅ Streamlined UI with Tailwind CSS
- ✅ Role-based dashboard with statistics

---

## 🚀 Quick Start

**New to this project?** Start here:

1. **[SETUP.md](SETUP.md)** - Complete step-by-step installation guide (start here!)
2. **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - Quick command reference card
3. **[GETTING_STARTED.md](GETTING_STARTED.md)** - First-time setup and testing
4. **[INSTALLATION_CHECKLIST.md](INSTALLATION_CHECKLIST.md)** - Verification checklist
5. **[QUICK_START.md](QUICK_START.md)** - Feature usage guide for teachers/students

---

## ✨ Features

### 👥 Role-Based Access Control

#### Admin Dashboard
- Manage all system users and roles
- Approve/reject teacher and student registrations
- View comprehensive system statistics
- Monitor course and submission activity
- User account management and account status updates

#### Teacher Portal
- Create and manage multiple courses
- Organize courses into weeks
- Create and assign assignments with deadlines
- Review student submissions
- Grade submissions with detailed feedback
- Track student progress and performance
- Manage course enrollments

#### Student Dashboard
- Browse and search available courses
- Enroll in courses with enrollment codes
- View enrolled courses and materials
- Submit assignments with file attachments
- Track submission status and grades
- View detailed feedback from teachers
- Monitor academic progress

### 🎯 Core Features

- **User Registration & Approval**: Secure registration with role-based approval workflow
- **Course Organization**: Create courses with week-based structure and detailed descriptions
- **Assignment Management**: Create assignments with max marks, due dates, and file uploads
- **Submission System**: Students can submit work with files and optional notes
- **Grading & Feedback**: Teachers can grade submissions and provide detailed feedback
- **File Management**: Secure upload and download of course materials, assignments, and submissions
- **User Profiles**: Comprehensive profile management for all user types with avatar support
- **Progress Tracking**: Monitor student progress through courses and assignments
- **Responsive Design**: Mobile-friendly interface that works on all devices

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **Backend** | Python 3.9+ |
| **Framework** | Django (latest stable) |
| **Database** | SQLite (development), supports PostgreSQL/MySQL for production |
| **Frontend** | HTML5, CSS3 |
| **Styling** | Tailwind CSS (via CDN) |
| **Scripting** | Vanilla JavaScript |
| **Templates** | Django Template Engine |
| **File Handling** | Django FileField with form uploads |

## Project Structure

```
LMS_Cursor/
├── lms/                    # Core LMS application
│   ├── models.py          # User, Profile, Course, Enrollment, Assignment, Submission
│   ├── views.py           # All views for Admin, Teacher, Student
│   ├── forms.py           # Django forms for registration, courses, assignments
│   ├── urls.py            # URL routing
│   └── admin.py           # Django admin configuration
├── lms_project/           # Django project settings
│   ├── settings.py        # Project settings
│   └── urls.py            # Main URL configuration
├── templates/             # HTML templates
│   └── lms/
│       ├── admin/         # Admin templates
│       ├── teacher/       # Teacher templates
│       └── student/       # Student templates
├── static/                # Static files (CSS, JS, images)
├── media/                 # User-uploaded files (assignments, submissions, profiles)
├── manage.py              # Django management script
└── requirements.txt       # Python dependencies
```

## 📦 Installation & Setup

### Prerequisites

- **Python 3.9+** (Download from [python.org](https://www.python.org/downloads/))
- **pip** (comes with Python)
- **Git** (optional, for cloning the repository)

### Quick Setup (5 minutes)

**For complete instructions, see [SETUP.md](SETUP.md)**

```bash
# 1. Clone or download the project
git clone <repository-url>
cd LMS_Sonargaon

# 2. Create virtual environment
python -m venv .venv

# 3. Activate virtual environment
.venv\Scripts\activate              # Windows
source .venv/bin/activate           # macOS/Linux

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run database migrations
python manage.py migrate

# 6. Create admin user (follow prompts)
python create_admin.py

# 7. Start development server
python manage.py runserver

# 8. Access the application
# Open browser and navigate to: http://127.0.0.1:8000/
```

### Verification

After setup, verify everything is working:
- ✅ Server runs without errors
- ✅ Access login page at http://127.0.0.1:8000/login/
- ✅ Admin credentials work
- ✅ Can navigate to dashboard

---

## 📖 Documentation

Comprehensive guides organized by user type:

### 🚀 For Getting Started

| Document | Purpose |
|----------|---------|
| **[SETUP.md](SETUP.md)** | Complete installation guide with troubleshooting |
| **[QUICK_START.md](QUICK_START.md)** | Getting started guide for teachers & students |
| **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** | Quick command reference card |
| **[GETTING_STARTED.md](GETTING_STARTED.md)** | First-time setup and testing |
| **[INSTALLATION_CHECKLIST.md](INSTALLATION_CHECKLIST.md)** | Verification checklist |

### 👨‍💻 For Developers

| Document | Purpose |
|----------|---------|
| **[IMPLEMENTATION_NOTES.md](IMPLEMENTATION_NOTES.md)** | Technical implementation details |
| **[MODEL_DESIGN.md](MODEL_DESIGN.md)** | Database model architecture |

---

## 🚀 Running the Application

Once installation is complete:

```bash
# Activate virtual environment
.venv\Scripts\activate              # Windows
source .venv/bin/activate           # macOS/Linux

# Start development server
python manage.py runserver
```

**Access the application:**
- 🌐 Main URL: http://127.0.0.1:8000/
- 🔐 Login: http://127.0.0.1:8000/login/
- 📝 Register: http://127.0.0.1:8000/register/
- 👑 Admin Panel: http://127.0.0.1:8000/admin/

### Admin User Creation

**Recommended: Using the provided script** ⭐

A convenience script is included in the project:

```bash
python create_admin.py
```

Follow the prompts to enter username, email, and password. The admin account will be created automatically with all necessary permissions.

**Alternative: Manual method using Django shell**

```bash
python manage.py shell
```

Then execute:

```python
from lms.models import User
user = User.objects.get(username='your_username')
user.role = 'ADMIN'
user.is_approved = True
user.is_staff = True
user.is_superuser = True
user.save()
exit()
```

## 📊 Sample Data & Features Walkthrough

### Admin Workflow

1. **Login as Admin**: Use admin credentials created during setup
2. **View Dashboard**: See system statistics and user counts
3. **Manage Users**: View all registered users and their roles
4. **Approve Registrations**: Check "Pending Users" section and approve teachers/students
5. **Monitor Activity**: View courses and submission statistics

### Teacher Workflow

1. **Register**: Fill out registration form and select "Teacher" role
2. **Wait for Approval**: Admin must approve your account before login
3. **Login**: Use approved credentials to access teacher dashboard
4. **Create Course**: Navigate to "My Courses" → "Create New Course"
5. **Add Weeks**: Organize course into weeks with descriptions
6. **Create Assignments**: Add assignments with deadlines and max marks
7. **Grade Submissions**: Review student submissions and provide grades with feedback

### Student Workflow

1. **Register**: Fill out registration form and select "Student" role
2. **Wait for Approval**: Admin must approve your account before login
3. **Login**: Access student dashboard
4. **Browse Courses**: View available courses in the catalog
5. **Enroll**: Enter course code and enroll in courses
6. **Submit Assignments**: Upload files and submit work with optional notes
7. **View Grades**: Check submission status, feedback, and grades

---

## 🗂️ Project Structure Explained

### Models (`lms/models.py`):

- **User**: Custom user model with role and approval status
- **Profile**: User profile information
- **Course**: Course information linked to Teacher
- **Enrollment**: Student-Course relationship
- **Assignment**: Course assignments
- **Submission**: Student assignment submissions with grades

### Views (`lms/views.py`):

- Authentication views (login, register, logout)
- Admin views (dashboard, user management, approvals)
- Teacher views (courses, assignments, grading)
- Student views (enrollment, submissions, grades)

### Forms (`lms/forms.py`):

- UserRegistrationForm
- ProfileUpdateForm
- CourseForm
- AssignmentForm
- SubmissionForm
- GradeSubmissionForm

## Important Notes

1. **Media Files**: User-uploaded files (profiles, assignments, submissions) are stored in the `media/` directory. Make sure this directory exists and has write permissions.

2. **Static Files**: Static files are served from the `static/` directory. In production, you'll need to configure proper static file serving.

3. **Security**: This is a development setup. For production:

   - Change `SECRET_KEY` in settings.py
   - Set `DEBUG = False`
   - Configure proper database (PostgreSQL, MySQL, etc.)
   - Set up proper static/media file serving
   - Use environment variables for sensitive data

4. **Approval System**: Teachers and Students cannot log in until their accounts are approved by an Admin. The `is_approved` field controls this.

## Troubleshooting

### Migration Issues:

If you encounter migration errors, try:

```bash
python manage.py makemigrations lms
python manage.py migrate
```

### Static Files Not Loading:

Make sure you've created the `static/` directory and run:

```bash
python manage.py collectstatic
```

### Media Files Not Accessible:

Ensure the `media/` directory exists and check `MEDIA_URL` and `MEDIA_ROOT` in settings.py.

## License

This project is created for educational purposes (BSc Final Year Project).

## Support

For issues or questions, please refer to the Django documentation or contact your project supervisor.

---

**Happy Learning! 🎓**
