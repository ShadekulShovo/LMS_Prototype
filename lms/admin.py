from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Profile, Course, Enrollment, Assignment, Submission


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Admin interface for User model."""
    list_display = ['username', 'email', 'role', 'is_approved', 'is_active', 'date_joined']
    list_filter = ['role', 'is_approved', 'is_active', 'date_joined']
    fieldsets = BaseUserAdmin.fieldsets + (
        ('LMS Fields', {'fields': ('role', 'is_approved')}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('LMS Fields', {'fields': ('role', 'is_approved')}),
    )


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    """Admin interface for Profile model."""
    list_display = ['full_name', 'user', 'department', 'created_at']
    search_fields = ['full_name', 'user__username', 'student_id', 'teacher_id']


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    """Admin interface for Course model."""
    list_display = ['code', 'title', 'teacher', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['code', 'title', 'teacher__username']


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    """Admin interface for Enrollment model."""
    list_display = ['student', 'course', 'status', 'enrolled_at']
    list_filter = ['status', 'enrolled_at']
    search_fields = ['student__username', 'course__code']


@admin.register(Assignment)
class AssignmentAdmin(admin.ModelAdmin):
    """Admin interface for Assignment model."""
    list_display = ['title', 'course', 'due_date', 'created_at']
    list_filter = ['due_date', 'created_at']
    search_fields = ['title', 'course__code']


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    """Admin interface for Submission model."""
    list_display = ['student', 'assignment', 'grade', 'submitted_at']
    list_filter = ['submitted_at', 'grade']
    search_fields = ['student__username', 'assignment__title']

