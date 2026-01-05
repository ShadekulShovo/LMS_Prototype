from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Count, Q
from django.utils import timezone
from .models import User, Profile, Course, Enrollment, Assignment, Submission, Week, WeekProgress
from .forms import (
    UserRegistrationForm, ProfileUpdateForm, CourseForm, WeekForm,
    AssignmentForm, SubmissionForm, GradeSubmissionForm, CourseEnrollmentPasswordForm
)


def is_admin(user):
    """Check if user is admin."""
    return user.is_authenticated and user.role == 'ADMIN'


def is_teacher(user):
    """Check if user is teacher."""
    return user.is_authenticated and user.role == 'TEACHER'


def is_student(user):
    """Check if user is student."""
    return user.is_authenticated and user.role == 'STUDENT'


def home(request):
    """Home page."""
    return render(request, 'lms/home.html')


def register(request):
    """Registration view for Teachers and Students."""
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful! Please wait for admin approval before logging in.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'lms/register.html', {'form': form})


def login_view(request):
    """Custom login view with approval check."""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            if not user.is_approved:
                messages.error(request, 'Your account is pending approval. Please wait for admin approval.')
                return render(request, 'lms/login.html')
            login(request, user)
            return redirect('dashboard_redirect')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'lms/login.html')


def logout_view(request):
    """Custom logout view that handles GET requests."""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


@login_required
def dashboard_redirect(request):
    """Redirect user to appropriate dashboard based on role."""
    if request.user.role == 'ADMIN':
        return redirect('admin_dashboard')
    elif request.user.role == 'TEACHER':
        return redirect('teacher_dashboard')
    elif request.user.role == 'STUDENT':
        return redirect('student_dashboard')
    else:
        messages.error(request, 'Invalid user role.')
        return redirect('home')


# ==================== ADMIN VIEWS ====================

@login_required
@user_passes_test(is_admin)
def admin_dashboard(request):
    """Admin dashboard with statistics."""
    stats = {
        'total_teachers': User.objects.filter(role='TEACHER').count(),
        'total_students': User.objects.filter(role='STUDENT').count(),
        'total_courses': Course.objects.count(),
        'pending_approvals': User.objects.filter(is_approved=False, role__in=['TEACHER', 'STUDENT']).count(),
    }
    return render(request, 'lms/admin/dashboard.html', {'stats': stats})


@login_required
@user_passes_test(is_admin)
def admin_user_list(request):
    """List all users filtered by role."""
    role_filter = request.GET.get('role', '')
    users = User.objects.all()
    
    if role_filter:
        users = users.filter(role=role_filter)
    
    users = users.select_related('profile').order_by('-date_joined')
    return render(request, 'lms/admin/user_list.html', {'users': users, 'role_filter': role_filter})


@login_required
@user_passes_test(is_admin)
def admin_pending_users(request):
    """List and manage pending user approvals."""
    pending_users = User.objects.filter(is_approved=False, role__in=['TEACHER', 'STUDENT']).select_related('profile')
    return render(request, 'lms/admin/pending_users.html', {'pending_users': pending_users})


@login_required
@user_passes_test(is_admin)
def admin_approve_user(request, user_id):
    """Approve a pending user."""
    user = get_object_or_404(User, id=user_id)
    if not user.is_approved:
        user.is_approved = True
        user.save()
        messages.success(request, f'{user.username} has been approved and can now log in.')
    return redirect('admin_pending_users')


@login_required
@user_passes_test(is_admin)
def admin_reject_user(request, user_id):
    """Reject a pending user (deactivate)."""
    user = get_object_or_404(User, id=user_id)
    user.is_active = False
    user.save()
    messages.success(request, f'{user.username} has been rejected and deactivated.')
    return redirect('admin_pending_users')


@login_required
@user_passes_test(is_admin)
def admin_toggle_user_status(request, user_id):
    """Toggle user active status."""
    user = get_object_or_404(User, id=user_id)
    user.is_active = not user.is_active
    user.save()
    status = 'activated' if user.is_active else 'deactivated'
    messages.success(request, f'{user.username} has been {status}.')
    return redirect('admin_user_list')


@login_required
@user_passes_test(is_admin)
def admin_course_list(request):
    """List all courses."""
    courses = Course.objects.select_related('teacher', 'teacher__profile').all()
    return render(request, 'lms/admin/course_list.html', {'courses': courses})


# ==================== TEACHER VIEWS ====================

@login_required
@user_passes_test(is_teacher)
def teacher_dashboard(request):
    """Teacher dashboard with statistics."""
    courses = Course.objects.filter(teacher=request.user)
    total_students = Enrollment.objects.filter(course__teacher=request.user, status='ACTIVE').values('student').distinct().count()
    upcoming_assignments = Assignment.objects.filter(course__teacher=request.user, due_date__gte=timezone.now()).order_by('due_date')[:5]
    
    stats = {
        'total_courses': courses.count(),
        'total_students': total_students,
    }
    
    return render(request, 'lms/teacher/dashboard.html', {
        'stats': stats,
        'upcoming_assignments': upcoming_assignments
    })


@login_required
@user_passes_test(is_teacher)
def teacher_profile(request):
    """View teacher profile."""
    profile, created = Profile.objects.get_or_create(user=request.user)
    return render(request, 'lms/teacher/profile.html', {'profile': profile})


@login_required
@user_passes_test(is_teacher)
def teacher_profile_update(request):
    """Update teacher profile."""
    profile, created = Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=profile, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('teacher_profile')
    else:
        form = ProfileUpdateForm(instance=profile, user=request.user)
    
    return render(request, 'lms/teacher/profile_update.html', {'form': form})


@login_required
@user_passes_test(is_teacher)
def teacher_course_list(request):
    """List teacher's courses."""
    courses = Course.objects.filter(teacher=request.user).annotate(
        student_count=Count('enrollments', filter=Q(enrollments__status='ACTIVE'))
    )
    return render(request, 'lms/teacher/course_list.html', {'courses': courses})


@login_required
@user_passes_test(is_teacher)
def teacher_course_create(request):
    """Create a new course."""
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save(commit=False)
            course.teacher = request.user
            course.save()
            messages.success(request, 'Course created successfully! Now you can add weekly content.')
            return redirect('teacher_course_list')
    else:
        form = CourseForm()
    return render(request, 'lms/teacher/course_form.html', {'form': form, 'title': 'Create Course'})


@login_required
@user_passes_test(is_teacher)
def teacher_course_update(request, course_id):
    """Update a course (only own courses)."""
    course = get_object_or_404(Course, id=course_id, teacher=request.user)
    
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course updated successfully!')
            return redirect('teacher_course_list')
    else:
        form = CourseForm(instance=course)
    
    return render(request, 'lms/teacher/course_form.html', {'form': form, 'title': 'Update Course', 'course': course})


@login_required
@user_passes_test(is_teacher)
def teacher_course_delete(request, course_id):
    """Delete a course (only own courses)."""
    course = get_object_or_404(Course, id=course_id, teacher=request.user)
    
    if request.method == 'POST':
        course.delete()
        messages.success(request, 'Course deleted successfully!')
        return redirect('teacher_course_list')
    
    return render(request, 'lms/teacher/course_delete.html', {'course': course})


@login_required
@user_passes_test(is_teacher)
def teacher_course_students(request, course_id):
    """View students enrolled in a course with their progress."""
    course = get_object_or_404(Course, id=course_id, teacher=request.user)
    enrollments = Enrollment.objects.filter(course=course, status='ACTIVE').select_related('student', 'student__profile')
    
    # Calculate progress for each student
    weeks = Week.objects.filter(course=course)
    total_weeks = weeks.count()
    
    student_progress = {}
    for enrollment in enrollments:
        completed_weeks = WeekProgress.objects.filter(
            student=enrollment.student,
            week__course=course,
            is_completed=True
        ).count()
        progress_percentage = (completed_weeks / total_weeks * 100) if total_weeks > 0 else 0
        student_progress[enrollment.student.id] = {
            'completed': completed_weeks,
            'total': total_weeks,
            'percentage': progress_percentage
        }
    
    return render(request, 'lms/teacher/course_students.html', {
        'course': course,
        'enrollments': enrollments,
        'student_progress': student_progress,
        'total_weeks': total_weeks
    })


@login_required
@user_passes_test(is_teacher)
def teacher_course_weeks(request, course_id):
    """Manage weeks for a course."""
    course = get_object_or_404(Course, id=course_id, teacher=request.user)
    weeks = Week.objects.filter(course=course).order_by('week_number')
    return render(request, 'lms/teacher/course_weeks.html', {'course': course, 'weeks': weeks})


@login_required
@user_passes_test(is_teacher)
def teacher_week_create(request, course_id):
    """Create a new week for a course."""
    course = get_object_or_404(Course, id=course_id, teacher=request.user)
    
    if request.method == 'POST':
        form = WeekForm(request.POST)
        if form.is_valid():
            week = form.save(commit=False)
            week.course = course
            week.save()
            messages.success(request, f'Week {week.week_number} created successfully!')
            return redirect('teacher_course_weeks', course_id=course_id)
    else:
        form = WeekForm()
    
    return render(request, 'lms/teacher/week_form.html', {'form': form, 'course': course, 'title': 'Create Week'})


@login_required
@user_passes_test(is_teacher)
def teacher_week_update(request, course_id, week_id):
    """Update a week for a course."""
    course = get_object_or_404(Course, id=course_id, teacher=request.user)
    week = get_object_or_404(Week, id=week_id, course=course)
    
    if request.method == 'POST':
        form = WeekForm(request.POST, instance=week)
        if form.is_valid():
            form.save()
            messages.success(request, f'Week {week.week_number} updated successfully!')
            return redirect('teacher_course_weeks', course_id=course_id)
    else:
        form = WeekForm(instance=week)
    
    return render(request, 'lms/teacher/week_form.html', {'form': form, 'course': course, 'week': week, 'title': f'Edit Week {week.week_number}'})


@login_required
@user_passes_test(is_teacher)
def teacher_week_delete(request, course_id, week_id):
    """Delete a week from a course."""
    course = get_object_or_404(Course, id=course_id, teacher=request.user)
    week = get_object_or_404(Week, id=week_id, course=course)
    
    if request.method == 'POST':
        week.delete()
        messages.success(request, f'Week {week.week_number} deleted successfully!')
        return redirect('teacher_course_weeks', course_id=course_id)
    
    return render(request, 'lms/teacher/week_delete.html', {'course': course, 'week': week})



@login_required
@user_passes_test(is_teacher)
def teacher_assignment_list(request, course_id):
    """List assignments for a course."""
    course = get_object_or_404(Course, id=course_id, teacher=request.user)
    assignments = Assignment.objects.filter(course=course).annotate(
        submission_count=Count('submissions')
    )
    return render(request, 'lms/teacher/assignment_list.html', {'course': course, 'assignments': assignments})


@login_required
@user_passes_test(is_teacher)
def teacher_assignment_create(request, course_id):
    """Create an assignment for a course."""
    course = get_object_or_404(Course, id=course_id, teacher=request.user)
    
    if request.method == 'POST':
        form = AssignmentForm(request.POST, request.FILES, course=course)
        if form.is_valid():
            assignment = form.save(commit=False)
            assignment.course = course
            assignment.save()
            messages.success(request, 'Assignment created successfully!')
            return redirect('teacher_assignment_list', course_id=course_id)
    else:
        form = AssignmentForm(course=course)
    
    return render(request, 'lms/teacher/assignment_form.html', {'form': form, 'course': course, 'title': 'Create Assignment'})


@login_required
@user_passes_test(is_teacher)
def teacher_assignment_update(request, assignment_id):
    """Update an assignment (can edit after creation)."""
    assignment = get_object_or_404(Assignment, id=assignment_id, course__teacher=request.user)
    course = assignment.course
    
    if request.method == 'POST':
        form = AssignmentForm(request.POST, request.FILES, instance=assignment, course=course)
        if form.is_valid():
            form.save()
            messages.success(request, 'Assignment updated successfully!')
            return redirect('teacher_assignment_list', course_id=course.id)
    else:
        form = AssignmentForm(instance=assignment, course=course)
    
    return render(request, 'lms/teacher/assignment_form.html', {'form': form, 'course': course, 'assignment': assignment, 'title': 'Edit Assignment'})


@login_required
@user_passes_test(is_teacher)
def teacher_submission_list(request, assignment_id):
    """List submissions for an assignment."""
    assignment = get_object_or_404(Assignment, id=assignment_id, course__teacher=request.user)
    submissions = Submission.objects.filter(assignment=assignment).select_related('student', 'student__profile')
    return render(request, 'lms/teacher/submission_list.html', {'assignment': assignment, 'submissions': submissions})


@login_required
@user_passes_test(is_teacher)
def teacher_grade_submission(request, submission_id):
    """Grade a submission."""
    submission = get_object_or_404(Submission, id=submission_id, assignment__course__teacher=request.user)
    
    if request.method == 'POST':
        form = GradeSubmissionForm(request.POST, instance=submission, submission=submission)
        if form.is_valid():
            submission = form.save(commit=False)
            submission.graded_at = timezone.now()
            submission.save()
            messages.success(request, 'Submission graded successfully!')
            return redirect('teacher_submission_list', assignment_id=submission.assignment.id)
    else:
        form = GradeSubmissionForm(instance=submission, submission=submission)
    
    return render(request, 'lms/teacher/grade_submission.html', {'form': form, 'submission': submission})


# ==================== STUDENT VIEWS ====================

@login_required
@user_passes_test(is_student)
def student_dashboard(request):
    """Student dashboard with statistics."""
    enrollments = Enrollment.objects.filter(student=request.user, status='ACTIVE')
    upcoming_assignments = Assignment.objects.filter(
        course__enrollments__student=request.user,
        course__enrollments__status='ACTIVE',
        due_date__gte=timezone.now()
    ).order_by('due_date')[:5]
    
    recent_grades = Submission.objects.filter(
        student=request.user,
        grade__isnull=False
    ).select_related('assignment', 'assignment__course').order_by('-submitted_at')[:5]
    
    stats = {
        'enrolled_courses': enrollments.count(),
    }
    
    return render(request, 'lms/student/dashboard.html', {
        'stats': stats,
        'upcoming_assignments': upcoming_assignments,
        'recent_grades': recent_grades
    })


@login_required
@user_passes_test(is_student)
def student_profile(request):
    """View student profile."""
    profile, created = Profile.objects.get_or_create(user=request.user)
    return render(request, 'lms/student/profile.html', {'profile': profile})


@login_required
@user_passes_test(is_student)
def student_profile_update(request):
    """Update student profile."""
    profile, created = Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, request.FILES, instance=profile, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('student_profile')
    else:
        form = ProfileUpdateForm(instance=profile, user=request.user)
    
    return render(request, 'lms/student/profile_update.html', {'form': form})


@login_required
@user_passes_test(is_student)
def course_catalog(request):
    """Browse all available courses."""
    courses = Course.objects.filter(is_active=True).select_related('teacher', 'teacher__profile').annotate(
        enrollment_count=Count('enrollments', filter=Q(enrollments__status='ACTIVE'))
    )
    
    # Check which courses student is already enrolled in
    enrolled_course_ids = Enrollment.objects.filter(
        student=request.user, 
        status='ACTIVE'
    ).values_list('course_id', flat=True)
    
    return render(request, 'lms/student/course_catalog.html', {
        'courses': courses,
        'enrolled_course_ids': enrolled_course_ids
    })


@login_required
@user_passes_test(is_student)
def student_enroll_course(request, course_id):
    """Enroll in a course (with password check if protected)."""
    course = get_object_or_404(Course, id=course_id, is_active=True)
    
    # Check if already enrolled
    if Enrollment.objects.filter(student=request.user, course=course).exists():
        messages.warning(request, 'You are already enrolled in this course.')
        return redirect('course_catalog')
    
    # If course is password protected, require password
    if course.is_password_protected:
        if request.method == 'POST':
            form = CourseEnrollmentPasswordForm(request.POST)
            if form.is_valid():
                entered_password = form.cleaned_data['password']
                if entered_password == course.password:
                    # Password correct, create enrollment
                    Enrollment.objects.create(student=request.user, course=course, status='ACTIVE')
                    messages.success(request, f'Successfully enrolled in {course.code}!')
                    return redirect('student_my_courses')
                else:
                    messages.error(request, 'Incorrect course password. Please try again.')
        else:
            form = CourseEnrollmentPasswordForm()
        
        return render(request, 'lms/student/course_password.html', {'form': form, 'course': course})
    else:
        # No password required, create enrollment directly
        Enrollment.objects.create(student=request.user, course=course, status='ACTIVE')
        messages.success(request, f'Successfully enrolled in {course.code}!')
        return redirect('student_my_courses')


@login_required
@user_passes_test(is_student)
def student_my_courses(request):
    """View enrolled courses."""
    enrollments = Enrollment.objects.filter(
        student=request.user, 
        status='ACTIVE'
    ).select_related('course', 'course__teacher', 'course__teacher__profile')
    return render(request, 'lms/student/my_courses.html', {'enrollments': enrollments})


@login_required
@user_passes_test(is_student)
def student_course_detail(request, course_id):
    """View course details with weekly content and progress."""
    course = get_object_or_404(Course, id=course_id)
    # Verify enrollment
    enrollment = get_object_or_404(Enrollment, student=request.user, course=course, status='ACTIVE')
    
    weeks = Week.objects.filter(course=course).order_by('week_number')
    
    # Get student's progress on each week
    week_progress = {}
    for week in weeks:
        progress, created = WeekProgress.objects.get_or_create(student=request.user, week=week)
        week_progress[week.id] = progress
    
    # Calculate course progress
    total_weeks = weeks.count()
    completed_weeks = sum(1 for wp in week_progress.values() if wp.is_completed)
    progress_percentage = (completed_weeks / total_weeks * 100) if total_weeks > 0 else 0
    
    return render(request, 'lms/student/course_detail.html', {
        'course': course,
        'weeks': weeks,
        'week_progress': week_progress,
        'completed_weeks': completed_weeks,
        'total_weeks': total_weeks,
        'progress_percentage': progress_percentage
    })


@login_required
@user_passes_test(is_student)
def student_mark_week_done(request, week_id):
    """Mark a week as completed."""
    week = get_object_or_404(Week, id=week_id)
    # Verify enrollment
    enrollment = get_object_or_404(Enrollment, student=request.user, course=week.course, status='ACTIVE')
    
    if request.method == 'POST':
        progress, created = WeekProgress.objects.get_or_create(student=request.user, week=week)
        progress.is_completed = True
        progress.completed_at = timezone.now()
        progress.save()
        messages.success(request, f'Week {week.week_number} marked as complete!')
    
    return redirect('student_course_detail', course_id=week.course.id)


@login_required
@user_passes_test(is_student)
def student_assignment_list(request, course_id):
    """View assignments for an enrolled course."""
    course = get_object_or_404(Course, id=course_id)
    # Verify enrollment
    enrollment = get_object_or_404(Enrollment, student=request.user, course=course, status='ACTIVE')
    
    assignments = Assignment.objects.filter(course=course).annotate(
        has_submission=Count('submissions', filter=Q(submissions__student=request.user))
    )
    
    return render(request, 'lms/student/assignment_list.html', {'course': course, 'assignments': assignments})


@login_required
@user_passes_test(is_student)
def student_submission_create(request, assignment_id):
    """Create or update submission for an assignment."""
    assignment = get_object_or_404(Assignment, id=assignment_id)
    # Verify enrollment
    enrollment = get_object_or_404(Enrollment, student=request.user, course=assignment.course, status='ACTIVE')
    
    # Get or create submission
    submission, created = Submission.objects.get_or_create(
        assignment=assignment,
        student=request.user
    )
    
    if request.method == 'POST':
        form = SubmissionForm(request.POST, request.FILES, instance=submission)
        if form.is_valid():
            form.save()
            action = 'created' if created else 'updated'
            messages.success(request, f'Submission {action} successfully!')
            return redirect('student_assignment_list', course_id=assignment.course.id)
    else:
        form = SubmissionForm(instance=submission)
    
    return render(request, 'lms/student/submission_form.html', {'form': form, 'assignment': assignment, 'submission': submission})


@login_required
@user_passes_test(is_student)
def student_grades(request):
    """View all grades and feedback."""
    submissions = Submission.objects.filter(
        student=request.user
    ).select_related('assignment', 'assignment__course').order_by('-submitted_at')
    
    return render(request, 'lms/student/grades.html', {'submissions': submissions})

