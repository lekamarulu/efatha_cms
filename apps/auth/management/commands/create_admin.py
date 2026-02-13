"""
Management command to create an admin user
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from apps.auth.models import Role, RoleAssignment

User = get_user_model()


class Command(BaseCommand):
    help = 'Create an admin user for the system'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--email',
            type=str,
            help='Email address for the admin user',
            default='admin@efatha.com',
        )
        parser.add_argument(
            '--username',
            type=str,
            help='Username for the admin user',
            default='admin',
        )
        parser.add_argument(
            '--password',
            type=str,
            help='Password for the admin user',
        )
    
    def handle(self, *args, **options):
        email = options['email']
        username = options['username']
        password = options['password']
        
        if not password:
            self.stdout.write(
                self.style.WARNING('Password is required. Use --password option.')
            )
            return
        
        # Create or get admin user
        user, created = User.objects.get_or_create(
            email=email,
            defaults={
                'username': username,
                'first_name': 'System',
                'last_name': 'Administrator',
                'is_staff': True,
                'is_superuser': True,
                'is_active': True,
            }
        )
        
        if created:
            user.set_password(password)
            user.save()
            self.stdout.write(
                self.style.SUCCESS(f"Created admin user: {email}")
            )
        else:
            # Update existing user
            user.username = username
            user.is_staff = True
            user.is_superuser = True
            user.is_active = True
            user.set_password(password)
            user.save()
            self.stdout.write(
                self.style.SUCCESS(f"Updated admin user: {email}")
            )
        
        # Assign Administrator role
        try:
            admin_role = Role.objects.get(name='Administrator')
            assignment, assignment_created = RoleAssignment.objects.get_or_create(
                user=user,
                role=admin_role,
                defaults={
                    'is_active': True,
                }
            )
            if assignment_created:
                self.stdout.write(
                    self.style.SUCCESS(f"Assigned Administrator role to {email}")
                )
            else:
                self.stdout.write(
                    self.style.SUCCESS(f"Administrator role already assigned to {email}")
                )
        except Role.DoesNotExist:
            self.stdout.write(
                self.style.WARNING(
                    "Administrator role not found. Please run 'create_roles' command first."
                )
            )
        
        self.stdout.write(
            self.style.SUCCESS(f"Admin user setup complete! Login with {email}")
        )

