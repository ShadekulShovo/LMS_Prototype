from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


class User(AbstractUser):
    """
    Custom User model extending AbstractUser.
    Adds role and approval status for the LMS.
    """
    ROLE_CHOICES = [
        ('ADMIN', 'Admin'),
        ('TEACHER', 'Teacher'),
        ('STUDENT', 'Student'),
    ]
    
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='STUDENT')
    is_approved = models.BooleanField(default=False, help_text='Designates whether this user can log in.')
    
    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'


class Profile(models.Model):
    """
    User profile with additional information.
    One-to-One relationship with User.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    full_name = models.CharField(max_length=200)
    student_id = models.CharField(max_length=50, blank=True, null=True, help_text='For students')
    teacher_id = models.CharField(max_length=50, blank=True, null=True, help_text='For teachers')
    department = models.CharField(max_length=100, blank=True, null=True)
    photo = models.ImageField(upload_to='profiles/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.full_name} - {self.user.username}"
    
    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profiles'


class Course(models.Model):
    """
    Course model representing a course in the LMS.
    Each course belongs to a Teacher.
    Teachers can protect courses with a password for enrollment.
    """
    title = models.CharField(max_length=200)
    code = models.CharField(max_length=20, unique=True, help_text='Course code, e.g., CS101')
    description = models.TextField()
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='taught_courses', limit_choices_to={'role': 'TEACHER'})
    password = models.CharField(max_length=50, blank=True, null=True, help_text='Optional password to protect course enrollment')
    is_password_protected = models.BooleanField(default=False, help_text='Set True to require password for enrollment')
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.code} - {self.title}"
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Course'
        verbose_name_plural = 'Courses'


class Week(models.Model):
    """
    Week model for organizing course content by week.
    Teachers can design courses week by week.
    """
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='weeks')
    week_number = models.PositiveIntegerField()
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    content = models.TextField(blank=True, null=True, help_text='Week content/materials')
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.course.code} - Week {self.week_number}: {self.title}"
    
    class Meta:
        unique_together = ['course', 'week_number']
        ordering = ['course', 'week_number']
        verbose_name = 'Week'
        verbose_name_plural = 'Weeks'


class Enrollment(models.Model):
    """
    Enrollment model linking Students to Courses.
    Prevents duplicate enrollments with unique constraint.
    """
    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('DROPPED', 'Dropped'),
    ]
    
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments', limit_choices_to={'role': 'STUDENT'})
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrolled_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='ACTIVE')
    
    def __str__(self):
        return f"{self.student.username} - {self.course.code}"
    
    class Meta:
        unique_together = ['student', 'course']
        ordering = ['-enrolled_at']
        verbose_name = 'Enrollment'
        verbose_name_plural = 'Enrollments'


class Assignment(models.Model):
    """
    Assignment model for course assignments.
    Each assignment belongs to a Course.
    Teachers can set maximum marks and edit assignments after creation.
    """
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='assignments')
    week = models.ForeignKey(Week, on_delete=models.SET_NULL, null=True, blank=True, related_name='assignments', help_text='Optional: assign to a specific week')
    title = models.CharField(max_length=200)
    description = models.TextField()
    due_date = models.DateTimeField()
    max_marks = models.DecimalField(max_digits=5, decimal_places=2, default=100,
                                    validators=[MinValueValidator(0)],
                                    help_text='Maximum marks for this assignment')
    optional_file = models.FileField(upload_to='assignments/', blank=True, null=True, help_text='Optional file attachment for assignment')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.course.code} - {self.title}"
    
    class Meta:
        ordering = ['due_date']
        verbose_name = 'Assignment'
        verbose_name_plural = 'Assignments'


class Submission(models.Model):
    """
    Submission model for student assignment submissions.
    Each submission belongs to an Assignment and a Student.
    Teachers can grade submissions with feedback.
    """
    assignment = models.ForeignKey(Assignment, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='submissions', limit_choices_to={'role': 'STUDENT'})
    file = models.FileField(upload_to='submissions/')
    submitted_text = models.TextField(blank=True, null=True, help_text='Optional text submission')
    submitted_at = models.DateTimeField(auto_now_add=True)
    grade = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True, 
                                validators=[MinValueValidator(0)],
                                help_text='Grade given by teacher (out of max_marks)')
    feedback = models.TextField(blank=True, null=True, help_text='Teacher feedback')
    graded_at = models.DateTimeField(null=True, blank=True, help_text='When the submission was graded')
    
    def __str__(self):
        return f"{self.student.username} - {self.assignment.title}"
    
    class Meta:
        unique_together = ['assignment', 'student']
        ordering = ['-submitted_at']
        verbose_name = 'Submission'
        verbose_name_plural = 'Submissions'


class WeekProgress(models.Model):
    """
    WeekProgress model to track student progress in each week.
    Allows students to mark weeks as complete.
    """
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='week_progress', limit_choices_to={'role': 'STUDENT'})
    week = models.ForeignKey(Week, on_delete=models.CASCADE, related_name='progress')
    is_completed = models.BooleanField(default=False, help_text='Whether student has marked this week as done')
    completed_at = models.DateTimeField(null=True, blank=True, help_text='When the student marked week as done')
    
    def __str__(self):
        return f"{self.student.username} - {self.week}"
    
    class Meta:
        unique_together = ['student', 'week']
        verbose_name = 'Week Progress'
        verbose_name_plural = 'Week Progress'

