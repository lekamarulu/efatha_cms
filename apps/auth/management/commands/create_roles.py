"""
Management command to create default roles and permissions
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.auth.models import Role, Permission, RolePermission

User = get_user_model()


class Command(BaseCommand):
    help = 'Create default roles for the authentication system'
    
    def handle(self, *args, **options):
        # Define roles
        roles = [
            {
                'name': 'Administrator',
                'display_name': 'System Administrator',
                'description': 'Full system access with all permissions',
                'is_system_role': True,
                'priority': 100,
            },
            {
                'name': 'Pastor/Leader',
                'display_name': 'Pastor / Church Leader',
                'description': 'Leadership access to view and manage church activities',
                'is_system_role': True,
                'priority': 80,
            },
            {
                'name': 'Finance Team',
                'display_name': 'Finance Team Member',
                'description': 'Access to finance module and financial reports',
                'is_system_role': True,
                'priority': 60,
            },
            {
                'name': 'Secretary/Clerk',
                'display_name': 'Secretary / Clerk',
                'description': 'General administrative access, member registration',
                'is_system_role': True,
                'priority': 40,
            },
            {
                'name': 'Department Leader',
                'display_name': 'Department Leader',
                'description': 'Access to manage department-specific activities',
                'is_system_role': True,
                'priority': 30,
            },
            {
                'name': 'Member',
                'display_name': 'Church Member',
                'description': 'Basic read-only access to view public information',
                'is_system_role': True,
                'priority': 10,
            },
        ]
        
        # Create roles
        created_count = 0
        for role_data in roles:
            role, created = Role.objects.get_or_create(
                name=role_data['name'],
                defaults=role_data
            )
            if created:
                created_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f"Created role: {role.display_name}")
                )
            else:
                self.stdout.write(f"Role already exists: {role.display_name}")
        
        self.stdout.write(self.style.SUCCESS(f"Created {created_count} new roles"))
        
        # Define permissions by module
        permissions = [
            # Membership module
            {'name': 'membership.view_member', 'display_name': 'View Members', 'module': 'membership', 'codename': 'view'},
            {'name': 'membership.add_member', 'display_name': 'Add Members', 'module': 'membership', 'codename': 'add'},
            {'name': 'membership.change_member', 'display_name': 'Change Members', 'module': 'membership', 'codename': 'change'},
            {'name': 'membership.delete_member', 'display_name': 'Delete Members', 'module': 'membership', 'codename': 'delete'},
            {'name': 'membership.export_member', 'display_name': 'Export Members', 'module': 'membership', 'codename': 'export'},
            
            # Finance module
            {'name': 'finance.view_finance', 'display_name': 'View Finance', 'module': 'finance', 'codename': 'view'},
            {'name': 'finance.add_finance', 'display_name': 'Add Finance', 'module': 'finance', 'codename': 'add'},
            {'name': 'finance.change_finance', 'display_name': 'Change Finance', 'module': 'finance', 'codename': 'change'},
            {'name': 'finance.delete_finance', 'display_name': 'Delete Finance', 'module': 'finance', 'codename': 'delete'},
            {'name': 'finance.approve_finance', 'display_name': 'Approve Finance', 'module': 'finance', 'codename': 'approve'},
            {'name': 'finance.export_finance', 'display_name': 'Export Finance', 'module': 'finance', 'codename': 'export'},
            
            # Asset module
            {'name': 'asset.view_asset', 'display_name': 'View Assets', 'module': 'asset', 'codename': 'view'},
            {'name': 'asset.add_asset', 'display_name': 'Add Assets', 'module': 'asset', 'codename': 'add'},
            {'name': 'asset.change_asset', 'display_name': 'Change Assets', 'module': 'asset', 'codename': 'change'},
            {'name': 'asset.delete_asset', 'display_name': 'Delete Assets', 'module': 'asset', 'codename': 'delete'},
            
            # Global Setup module
            {'name': 'global_setup.view_setup', 'display_name': 'View Settings', 'module': 'global_setup', 'codename': 'view'},
            {'name': 'global_setup.change_setup', 'display_name': 'Change Settings', 'module': 'global_setup', 'codename': 'change'},
            
            # User Management
            {'name': 'auth.view_user', 'display_name': 'View Users', 'module': 'auth', 'codename': 'view'},
            {'name': 'auth.add_user', 'display_name': 'Add Users', 'module': 'auth', 'codename': 'add'},
            {'name': 'auth.change_user', 'display_name': 'Change Users', 'module': 'auth', 'codename': 'change'},
            {'name': 'auth.delete_user', 'display_name': 'Delete Users', 'module': 'auth', 'codename': 'delete'},
            {'name': 'auth.assign_roles', 'display_name': 'Assign Roles', 'module': 'auth', 'codename': 'assign'},
            
            # Reports
            {'name': 'reports.view_reports', 'display_name': 'View Reports', 'module': 'reports', 'codename': 'view'},
            {'name': 'reports.export_reports', 'display_name': 'Export Reports', 'module': 'reports', 'codename': 'export'},
        ]
        
        # Create permissions
        perm_created = 0
        for perm_data in permissions:
            perm, created = Permission.objects.get_or_create(
                name=perm_data['name'],
                defaults=perm_data
            )
            if created:
                perm_created += 1
        
        self.stdout.write(self.style.SUCCESS(f"Created {perm_created} permissions"))
        
        # Assign permissions to roles
        role_permissions = {
            'Administrator': ['*'],  # All permissions
            'Pastor/Leader': [
                'membership.view_member', 'membership.add_member', 'membership.change_member',
                'finance.view_finance',
                'asset.view_asset',
                'global_setup.view_setup',
                'reports.view_reports', 'reports.export_reports',
            ],
            'Finance Team': [
                'membership.view_member',
                'finance.view_finance', 'finance.add_finance', 'finance.change_finance',
                'finance.approve_finance', 'finance.export_finance',
                'reports.view_reports', 'reports.export_reports',
            ],
            'Secretary/Clerk': [
                'membership.view_member', 'membership.add_member', 'membership.change_member',
                'membership.export_member',
                'asset.view_asset',
                'reports.view_reports',
            ],
            'Department Leader': [
                'membership.view_member',
                'reports.view_reports',
            ],
            'Member': [
                'reports.view_reports',
            ],
        }
        
        for role_name, perms in role_permissions.items():
            try:
                role = Role.objects.get(name=role_name)
                if perms == ['*']:
                    # Assign all permissions to Administrator
                    all_perms = Permission.objects.all()
                    role.permissions.set(all_perms)
                    self.stdout.write(f"Assigned all permissions to {role_name}")
                else:
                    perms_to_assign = Permission.objects.filter(name__in=perms)
                    role.permissions.set(perms_to_assign)
                    self.stdout.write(f"Assigned {perms_to_assign.count()} permissions to {role_name}")
            except Role.DoesNotExist:
                self.stdout.write(self.style.WARNING(f"Role not found: {role_name}"))
        
        self.stdout.write(self.style.SUCCESS("Role setup completed!"))

