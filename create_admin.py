"""
Script to create an Admin user for the LMS.
Run this script after running migrations.
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lms_project.settings')
django.setup()

from lms.models import User, Profile

def create_admin():
    print("=" * 50)
    print("Create Admin User for LMS")
    print("=" * 50)
    
    username = input("Enter username: ").strip()
    if not username:
        print("Username cannot be empty!")
        return
    
    if User.objects.filter(username=username).exists():
        print(f"User '{username}' already exists!")
        return
    
    email = input("Enter email (optional): ").strip()
    password = input("Enter password: ").strip()
    if not password:
        print("Password cannot be empty!")
        return
    
    full_name = input("Enter full name: ").strip()
    if not full_name:
        full_name = username
    
    # Create user
    user = User.objects.create_user(
        username=username,
        email=email if email else f"{username}@lms.local",
        password=password
    )
    user.role = 'ADMIN'
    user.is_approved = True
    user.is_staff = True
    user.is_superuser = True
    user.save()
    
    # Create profile
    Profile.objects.create(
        user=user,
        full_name=full_name
    )
    
    print("\n" + "=" * 50)
    print(f"Admin user '{username}' created successfully!")
    print("=" * 50)
    print(f"You can now login with:")
    print(f"  Username: {username}")
    print(f"  Password: {password}")
    print("=" * 50)

if __name__ == '__main__':
    try:
        create_admin()
    except KeyboardInterrupt:
        print("\n\nOperation cancelled.")
    except Exception as e:
        print(f"\nError: {e}")

