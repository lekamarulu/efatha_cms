"""
Authentication App Admin Configuration
"""
from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
from .models import User, Role, Permission, RoleAssignment

UserModel = get_user_model()


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    """Admin for Role model."""
    list_display = ['name', 'display_name', 'priority', 'is_system_role', 'created_at']
    list_filter = ['is_system_role', 'created_at']
    search_fields = ['name', 'display_name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        (_('Role Information'), {
            'fields': ('name', 'display_name', 'description', 'priority')
        }),
        (_('System Settings'), {
            'fields': ('is_system_role',)
        }),
        (_('Timestamps'), {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(Permission)
class PermissionAdmin(admin.ModelAdmin):
    """Admin for Permission model."""
    list_display = ['name', 'display_name', 'module', 'codename']
    list_filter = ['module', 'created_at']
    search_fields = ['name', 'display_name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        (_('Permission Information'), {
            'fields': ('name', 'display_name', 'description', 'module', 'codename')
        }),
        (_('Timestamps'), {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


class RoleAssignmentInline(admin.TabularInline):
    """Inline for role assignments."""
    model = RoleAssignment
    extra = 0
    fk_name = 'user'
    readonly_fields = ['assigned_at', 'assigned_by']
    
    def has_add_permission(self, request, obj=None):
        """Prevent adding new role assignments through inline."""
        return False


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Admin for User model."""
    list_display = ['email', 'username', 'first_name', 'last_name', 'is_active', 'is_email_verified', 'date_joined']
    list_filter = ['is_active', 'is_email_verified', 'is_staff', 'is_superuser', 'date_joined']
    search_fields = ['email', 'username', 'first_name', 'last_name', 'phone']
    ordering = ['-date_joined']
    readonly_fields = ['date_joined', 'last_login']
    filter_horizontal = ['additional_permissions']
    
    fieldsets = (
        (_('Login Information'), {
            'fields': ('email', 'username', 'password')
        }),
        (_('Personal Information'), {
            'fields': ('first_name', 'last_name', 'phone', 'member')
        }),
        (_('Status'), {
            'fields': ('is_active', 'is_email_verified')
        }),
        (_('Permissions'), {
            'fields': ('is_staff', 'is_superuser', 'groups', 'user_permissions'),
            'classes': ('collapse',)
        }),
        (_('RBAC'), {
            'fields': ('additional_permissions',),
            'classes': ('collapse',)
        }),
        (_('Important Dates'), {
            'fields': ('last_login', 'date_joined'),
            'classes': ('collapse',)
        }),
    )
    
    add_fieldsets = (
        (_('Create User'), {
            'fields': ('email', 'username', 'password', 'password_confirm')
        }),
        (_('Personal Information'), {
            'fields': ('first_name', 'last_name', 'phone')
        }),
        (_('Status'), {
            'fields': ('is_active',)
        }),
        (_('Permissions'), {
            'fields': ('is_staff', 'is_superuser', 'groups'),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [RoleAssignmentInline]
    
    def get_readonly_fields(self, request, obj=None):
        """Make email read-only for existing users."""
        if obj:
            return ['email', 'date_joined', 'last_login']
        return []
    
    def has_delete_permission(self, request, obj=None):
        """Prevent deleting superusers."""
        if obj and obj.is_superuser:
            return False
        return super().has_delete_permission(request, obj)


@admin.register(RoleAssignment)
class RoleAssignmentAdmin(admin.ModelAdmin):
    """Admin for RoleAssignment model."""
    list_display = ['user', 'role', 'branch', 'assigned_by', 'is_active', 'assigned_at']
    list_filter = ['role', 'is_active', 'assigned_at']
    search_fields = ['user__email', 'user__username', 'role__name']
    readonly_fields = ['assigned_at']
    raw_id_fields = ['user', 'role', 'assigned_by', 'branch']
    
    fieldsets = (
        (_('Assignment'), {
            'fields': ('user', 'role', 'assigned_by')
        }),
        (_('Branch (Optional)'), {
            'fields': ('branch',)
        }),
        (_('Status'), {
            'fields': ('is_active', 'expires_at')
        }),
        (_('Timestamps'), {
            'fields': ('assigned_at',),
            'classes': ('collapse',)
        }),
    )

