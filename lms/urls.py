from django.urls import path
from . import views

urlpatterns = [
    # Public views
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_redirect, name='dashboard_redirect'),
    
    # Admin views
    path('admin-panel/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-panel/users/', views.admin_user_list, name='admin_user_list'),
    path('admin-panel/pending-users/', views.admin_pending_users, name='admin_pending_users'),
    path('admin-panel/approve-user/<int:user_id>/', views.admin_approve_user, name='admin_approve_user'),
    path('admin-panel/reject-user/<int:user_id>/', views.admin_reject_user, name='admin_reject_user'),
    path('admin-panel/toggle-user/<int:user_id>/', views.admin_toggle_user_status, name='admin_toggle_user_status'),
    path('admin-panel/courses/', views.admin_course_list, name='admin_course_list'),
    
    # Teacher views
    path('teacher/', views.teacher_dashboard, name='teacher_dashboard'),
    path('teacher/profile/', views.teacher_profile, name='teacher_profile'),
    path('teacher/profile/update/', views.teacher_profile_update, name='teacher_profile_update'),
    path('teacher/courses/', views.teacher_course_list, name='teacher_course_list'),
    path('teacher/courses/create/', views.teacher_course_create, name='teacher_course_create'),
    path('teacher/courses/<int:course_id>/update/', views.teacher_course_update, name='teacher_course_update'),
    path('teacher/courses/<int:course_id>/delete/', views.teacher_course_delete, name='teacher_course_delete'),
    path('teacher/courses/<int:course_id>/students/', views.teacher_course_students, name='teacher_course_students'),
    path('teacher/courses/<int:course_id>/weeks/', views.teacher_course_weeks, name='teacher_course_weeks'),
    path('teacher/courses/<int:course_id>/weeks/create/', views.teacher_week_create, name='teacher_week_create'),
    path('teacher/courses/<int:course_id>/weeks/<int:week_id>/update/', views.teacher_week_update, name='teacher_week_update'),
    path('teacher/courses/<int:course_id>/weeks/<int:week_id>/delete/', views.teacher_week_delete, name='teacher_week_delete'),
    path('teacher/courses/<int:course_id>/assignments/', views.teacher_assignment_list, name='teacher_assignment_list'),
    path('teacher/courses/<int:course_id>/assignments/create/', views.teacher_assignment_create, name='teacher_assignment_create'),
    path('teacher/assignments/<int:assignment_id>/update/', views.teacher_assignment_update, name='teacher_assignment_update'),
    path('teacher/assignments/<int:assignment_id>/submissions/', views.teacher_submission_list, name='teacher_submission_list'),
    path('teacher/submissions/<int:submission_id>/grade/', views.teacher_grade_submission, name='teacher_grade_submission'),
    
    # Student views
    path('student/', views.student_dashboard, name='student_dashboard'),
    path('student/profile/', views.student_profile, name='student_profile'),
    path('student/profile/update/', views.student_profile_update, name='student_profile_update'),
    path('student/courses/', views.course_catalog, name='course_catalog'),
    path('student/courses/enroll/<int:course_id>/', views.student_enroll_course, name='student_enroll_course'),
    path('student/my-courses/', views.student_my_courses, name='student_my_courses'),
    path('student/courses/<int:course_id>/', views.student_course_detail, name='student_course_detail'),
    path('student/weeks/<int:week_id>/mark-done/', views.student_mark_week_done, name='student_mark_week_done'),
    path('student/courses/<int:course_id>/assignments/', views.student_assignment_list, name='student_assignment_list'),
    path('student/assignments/<int:assignment_id>/submit/', views.student_submission_create, name='student_submission_create'),
    path('student/grades/', views.student_grades, name='student_grades'),
]

