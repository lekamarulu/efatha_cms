"""
Role-Based Access Control Mixins
Mixins for class-based views to enforce RBAC
"""
from django.views.generic import View
from django.contrib.auth.mixins import AccessMixin, LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.utils.translation import gettext_lazy as _


class RoleRequiredMixin(LoginRequiredMixin):
    """
    Mixin that requires the user to have a specific role.
    
    Usage:
        class MyView(RoleRequiredMixin, View):
            required_role = 'Administrator'
            # Or for multiple roles (any):
            # required_roles = ['Administrator', 'Pastor']
            # Or for multiple roles (all):
            # require_all_roles = True
    """
    required_role = None
    required_roles = None  # List of roles
    require_all_roles = False  # If True, user must have ALL roles
    
    def has_permission(self):
        """Check if user has the required role(s)."""
        if not self.request.user.is_authenticated:
            return False
        
        user = self.request.user
        
        # Superusers bypass role checks
        if user.is_superuser:
            return True
        
        if self.required_role:
            return user.has_role(self.required_role)
        
        if self.required_roles:
            if self.require_all_roles:
                return all(user.has_role(role) for role in self.required_roles)
            else:
                return user.has_any_role(self.required_roles)
        
        return False
    
    def handle_no_permission(self):
        """Handle permission denied."""
        raise PermissionDenied(
            _(f"You must have the required role to access this page.")
        )


class PermissionRequiredMixin(LoginRequiredMixin):
    """
    Mixin that requires the user to have a specific permission.
    
    Usage:
        class MyView(PermissionRequiredMixin, View):
            required_permission = 'membership.add_member'
            # Or for multiple permissions:
            # required_permissions = ['membership.add_member', 'membership.change_member']
    """
    required_permission = None
    required_permissions = None
    
    def has_permission(self):
        """Check if user has the required permission(s)."""
        if not self.request.user.is_authenticated:
            return False
        
        user = self.request.user
        
        # Superusers bypass permission checks
        if user.is_superuser:
            return True
        
        if self.required_permission:
            return user.has_permission(self.required_permission)
        
        if self.required_permissions:
            return any(
                user.has_permission(perm) 
                for perm in self.required_permissions
            )
        
        return False
    
    def handle_no_permission(self):
        """Handle permission denied."""
        raise PermissionDenied(
            _(f"You don't have permission to access this page.")
        )


class ModulePermissionMixin(LoginRequiredMixin):
    """
    Mixin that requires the user to have any permission in a module.
    
    Usage:
        class MyView(ModulePermissionMixin, View):
            required_module = 'membership'
    """
    required_module = None
    
    def has_permission(self):
        """Check if user has any permission in the required module."""
        if not self.request.user.is_authenticated:
            return False
        
        user = self.request.user
        
        # Superusers bypass module checks
        if user.is_superuser:
            return True
        
        if self.required_module:
            return user.has_module_permission(self.required_module)
        
        return False
    
    def handle_no_permission(self):
        """Handle permission denied."""
        raise PermissionDenied(
            _(f"You don't have access to this module.")
        )


class AdminRequiredMixin(LoginRequiredMixin):
    """
    Mixin that requires the user to be an administrator.
    
    Usage:
        class MyView(AdminRequiredMixin, View):
            pass
    """
    def has_permission(self):
        """Check if user is an administrator."""
        if not self.request.user.is_authenticated:
            return False
        
        user = self.request.user
        
        # Superusers are also admins
        if user.is_superuser:
            return True
        
        return user.has_role('Administrator')
    
    def handle_no_permission(self):
        """Handle permission denied."""
        raise PermissionDenied(
            _("You must be an Administrator to access this page.")
        )


class SuperuserRequiredMixin(LoginRequiredMixin):
    """
    Mixin that requires the user to be a superuser.
    
    Usage:
        class MyView(SuperuserRequiredMixin, View):
            pass
    """
    def has_permission(self):
        """Check if user is a superuser."""
        return self.request.user.is_authenticated and self.request.user.is_superuser
    
    def handle_no_permission(self):
        """Handle permission denied."""
        raise PermissionDenied(
            _("Only superusers can access this page.")
        )


class RolePermissionMixin:
    """
    Combined mixin that checks both roles and permissions.
    
    Usage:
        class MyView(RolePermissionMixin, View):
            required_roles = ['Administrator']
            required_permissions = ['membership.view_member']
    """
    required_roles = None
    required_permissions = None
    
    def has_permission(self):
        """Check if user has required role or permission."""
        if not self.request.user.is_authenticated:
            return False
        
        user = self.request.user
        
        # Superusers bypass all checks
        if user.is_superuser:
            return True
        
        # Check roles
        if self.required_roles:
            if user.has_any_role(self.required_roles):
                return True
        
        # Check permissions
        if self.required_permissions:
            if any(
                user.has_permission(perm) 
                for perm in self.required_permissions
            ):
                return True
        
        return False
    
    def handle_no_permission(self):
        """Handle permission denied."""
        raise PermissionDenied(
            _("You don't have permission to access this page.")
        )


class CurrentBranchMixin(View):
    """
    Mixin to get the user's current branch from their primary role assignment.
    """
    def get_current_branch(self):
        """Get the branch associated with the user's primary role."""
        user = self.request.user
        
        if user.is_superuser:
            # Superusers can access all branches
            return None
        
        role_assignment = user.roleassignment_set.filter(
            is_active=True,
            branch__isnull=False
        ).select_related('branch', 'role').first()
        
        if role_assignment:
            return role_assignment.branch
        
        return None
    
    def get_context_data(self, **kwargs):
        """Add current branch to context."""
        context = super().get_context_data(**kwargs)
        context['current_branch'] = self.get_current_branch()
        return context

