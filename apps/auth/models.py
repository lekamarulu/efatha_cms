"""
Authentication and Authorization Models
Custom User model with Role-Based Access Control (RBAC)
"""
import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.core.validators import MinLengthValidator
from django.utils.translation import gettext_lazy as _
from django.db.models import Q


class UserManager(BaseUserManager):
    """Custom user manager for the User model."""
    
    def create_user(self, email, password=None, **extra_fields):
        """Create and return a regular user."""
        if not email:
            raise ValueError(_('The Email must be set'))
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, email, password, **extra_fields):
        """Create and return a superuser."""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError(_('Superuser must have is_staff=True.'))
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(_('Superuser must have is_superuser=True.'))
        return self.create_user(email, password, **extra_fields)


class Role(models.Model):
    """
    Role model for RBAC.
    Pre-defined roles: Administrator, Pastor/Leader, Finance Team, 
    Secretary/Clerk, Department Leader, Member
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(
        max_length=50,
        unique=True,
        help_text=_("Unique role name (e.g., Administrator, Pastor)")
    )
    display_name = models.CharField(
        max_length=100,
        help_text=_("Human-readable name (e.g., Church Administrator)")
    )
    description = models.TextField(
        blank=True,
        help_text=_("Description of this role's responsibilities")
    )
    is_system_role = models.BooleanField(
        default=False,
        help_text=_("System roles cannot be deleted")
    )
    priority = models.IntegerField(
        default=0,
        help_text=_("Higher priority roles supersede lower ones")
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'role'
        ordering = ['-priority', 'name']
        verbose_name = _('Role')
        verbose_name_plural = _('Roles')
    
    def __str__(self):
        return self.display_name


class Permission(models.Model):
    """
    Permission model for fine-grained access control.
    Permissions can be grouped by module (e.g., membership, finance, asset).
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(
        max_length=100,
        unique=True,
        help_text=_("Unique permission name (e.g., membership.add_member)")
    )
    display_name = models.CharField(
        max_length=150,
        help_text=_("Human-readable name (e.g., Add Members)")
    )
    description = models.TextField(
        blank=True,
        help_text=_("Description of what this permission allows")
    )
    module = models.CharField(
        max_length=50,
        default='general',
        help_text=_("Module/category (e.g., membership, finance, asset)")
    )
    codename = models.CharField(
        max_length=100,
        help_text=_("Action codename (e.g., add, change, delete, view)")
    )
    roles = models.ManyToManyField(
        Role,
        related_name='permissions',
        through='RolePermission',
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'permission'
        ordering = ['module', 'display_name']
        verbose_name = _('Permission')
        verbose_name_plural = _('Permissions')
    
    def __str__(self):
        return f"{self.module}:{self.display_name}"


class RolePermission(models.Model):
    """
    Through model for Role-Permission many-to-many relationship.
    Allows specifying custom permissions per role if needed.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE)
    is_granted = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'role_permission'
        unique_together = ('role', 'permission')
    
    def __str__(self):
        return f"{self.role.name} -> {self.permission.name}"


class User(AbstractUser):
    """
    Custom User model extending Django's AbstractUser.
    - Linked to Member profile via UUID reference
    - Supports multiple roles via RoleAssignment
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    username = models.CharField(
        max_length=150,
        unique=True,
        validators=[MinLengthValidator(3)],
        help_text=_("Required. 3+ characters. Will be used for login.")
    )
    email = models.EmailField(
        unique=True,
        help_text=_("Required. Must be a valid email address")
    )
    phone = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        help_text=_("Optional phone number")
    )
    member = models.OneToOneField(
        'membership.Member',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='user',
        help_text=_("Link to Member profile (optional)")
    )
    is_active = models.BooleanField(default=True)
    is_email_verified = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(blank=True, null=True)
    
    # RBAC fields
    roles = models.ManyToManyField(
        Role,
        related_name='users',
        through='RoleAssignment',
        through_fields=('user', 'role'),
        blank=True
    )
    
    # Custom permissions (in addition to role-based)
    additional_permissions = models.ManyToManyField(
        Permission,
        related_name='users_with_additional',
        blank=True
    )

    # Override default AbstractUser relations to avoid reverse accessor clashes
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='efatha_user_set',
        related_query_name='efatha_user',
        blank=True,
        help_text=_('The groups this user belongs to.'),
        verbose_name=_('groups'),
    )

    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='efatha_user_permissions_set',
        related_query_name='efatha_user',
        blank=True,
        help_text=_('Specific permissions for this user.'),
        verbose_name=_('user permissions'),
    )

    objects = UserManager()
    
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
    
    class Meta:
        db_table = 'user'
        verbose_name = _('User')
        verbose_name_plural = _('Users')
        permissions = [
            ("can_assign_roles", "Can assign roles to users"),
            ("can_manage_permissions", "Can manage role permissions"),
        ]
    
    def __str__(self):
        return f"{self.email} ({self.get_full_name() or self.username})"
    
    def get_initials(self):
        """Return user initials from first and last name."""
        first = (self.first_name or '').strip()
        last = (self.last_name or '').strip()
        if first and last:
            return f"{first[0]}{last[0]}"
        elif first:
            return first[:2]
        elif self.username:
            return self.username[:2].upper()
        return self.email[:2].upper()

    
    def get_short_name(self):
        """Return the short name for the user."""
        if self.first_name:
            return self.first_name
        return self.username
    
    def get_all_roles(self):
        """Return all roles assigned to this user."""
        return self.roles.all()
    
    def get_all_permissions(self):
        """Return all permissions from user's roles plus additional permissions."""
        return Permission.objects.filter(
            roles__users=self,
            rolepermission__is_granted=True
        ).filter(
            Q(rolepermission__is_granted=True) | Q(users_with_additional=self)
        ).distinct()
    
    def has_role(self, role_name):
        """Check if user has a specific role."""
        return self.roles.filter(name=role_name).exists()
    
    def has_any_role(self, *role_names):
        """Check if user has any of the specified roles."""
        if len(role_names) == 1 and isinstance(role_names[0], (list, tuple, set)):
            names = list(role_names[0])
        else:
            names = list(role_names)
        return self.roles.filter(name__in=names).exists()
    
    def has_permission(self, permission_name):
        """Check if user has a specific permission."""
        if self.is_superuser:
            return True
        return self.get_all_permissions().filter(name=permission_name).exists()
    
    def has_module_permission(self, module_name):
        """Check if user has any permissions in a module."""
        if self.is_superuser:
            return True
        return self.get_all_permissions().filter(module=module_name).exists()
    
    def get_primary_role(self):
        """Return the user's highest priority role."""
        return self.roles.order_by('-priority').first()


class RoleAssignment(models.Model):
    """
    Through model for User-Role many-to-many relationship.
    Allows tracking when roles were assigned and by whom.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    role = models.ForeignKey(Role, on_delete=models.CASCADE)
    assigned_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='role_assignments_made',
        help_text=_("User who assigned this role")
    )
    branch = models.ForeignKey(
        'global_setup.Branch',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        help_text=_("Branch this role applies to (if branch-specific)")
    )
    is_active = models.BooleanField(default=True)
    assigned_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text=_("Optional expiration date for temporary roles")
    )
    
    class Meta:
        db_table = 'role_assignment'
        unique_together = ('user', 'role', 'branch')
        ordering = ['-assigned_at']
        verbose_name = _('Role Assignment')
        verbose_name_plural = _('Role Assignments')
    
    def __str__(self):
        branch_info = f" at {self.branch}" if self.branch else ""
        return f"{self.user.email} -> {self.role.name}{branch_info}"
    
    def is_expired(self):
        """Check if this role assignment has expired."""
        if self.expires_at is None:
            return False
        from django.utils import timezone
        return timezone.now() > self.expires_at
