"""
Simple script to create an Admin user for the LMS.
Modify the credentials below and run this script.
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lms_project.settings')
django.setup()

from lms.models import User, Profile

# ===== MODIFY THESE VALUES =====
USERNAME = 'admin'
EMAIL = 'admin@lms.local'
PASSWORD = 'admin123'  # Change this!
FULL_NAME = 'Administrator'
# ================================

try:
    if User.objects.filter(username=USERNAME).exists():
        print(f"User '{USERNAME}' already exists!")
        user = User.objects.get(username=USERNAME)
        user.role = 'ADMIN'
        user.is_approved = True
        user.is_staff = True
        user.is_superuser = True
        user.set_password(PASSWORD)
        user.save()
        print(f"User '{USERNAME}' updated to Admin!")
    else:
        # Create user
        user = User.objects.create_user(
            username=USERNAME,
            email=EMAIL,
            password=PASSWORD
        )
        user.role = 'ADMIN'
        user.is_approved = True
        user.is_staff = True
        user.is_superuser = True
        user.save()
        
        # Create profile
        Profile.objects.create(
            user=user,
            full_name=FULL_NAME
        )
        
        print("=" * 50)
        print("Admin user created successfully!")
        print("=" * 50)
        print(f"Username: {USERNAME}")
        print(f"Password: {PASSWORD}")
        print("=" * 50)
        print("\nIMPORTANT: Change the password after first login!")
        print("=" * 50)
except Exception as e:
    print(f"Error: {e}")

