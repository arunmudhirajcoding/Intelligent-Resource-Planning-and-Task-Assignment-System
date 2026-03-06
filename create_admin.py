import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'intelligent_resource.settings')
django.setup()

from accounts.models import CustomUser

def create_admin():
    email = 'admin@example.com'
    if not CustomUser.objects.filter(email=email).exists():
        CustomUser.objects.create_superuser(
            email=email,
            password='adminpassword',
            name='System Admin'
        )
        print(f"Superuser created: {email} / adminpassword")
    else:
        print(f"Superuser {email} already exists.")

if __name__ == "__main__":
    create_admin()
