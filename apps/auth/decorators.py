"""
Role-Based Access Control Decorators and Mixins
"""
from django.contrib.auth.decorators import user_passes_test, login_required
from django.core.exceptions import PermissionDenied
from django.utils.decorators import method_decorator
from django.utils.translation import gettext_lazy as _
from functools import wraps


def has_role(role_name):
    """
    Decorator to check if user has a specific role.
    
    Usage:
        @has_role('Administrator')
        def my_view(request):
            ...
    """
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                raise PermissionDenied(_("You must be logged in to access this page."))
            
            if request.user.has_role(role_name):
                return view_func(request, *args, **kwargs)
            
            raise PermissionDenied(
                _(f"You must have the '{role_name}' role to access this page.")
            )
        return wrapper
    return decorator


def has_any_role(*role_names):
    """
    Decorator to check if user has any of the specified roles.
    
    Usage:
        @has_any_role('Administrator', 'Pastor')
        def my_view(request):
            ...
    """
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                raise PermissionDenied(_("You must be logged in to access this page."))
            
            if request.user.has_any_role(role_names):
                return view_func(request, *args, **kwargs)
            
            raise PermissionDenied(
                _(f"You must have one of the following roles: {', '.join(role_names)}")
            )
        return wrapper
    return decorator


def has_all_roles(*role_names):
    """
    Decorator to check if user has all of the specified roles.
    
    Usage:
        @has_all_roles('Administrator', 'Finance Team')
        def my_view(request):
            ...
    """
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                raise PermissionDenied(_("You must be logged in to access this page."))
            
            missing_roles = [role for role in role_names if not request.user.has_role(role)]
            if not missing_roles:
                return view_func(request, *args, **kwargs)
            
            if len(missing_roles) == 1:
                msg = _(f"You must have the '{missing_roles[0]}' role to access this page.")
            else:
                msg = _(f"You must have all of these roles: {', '.join(missing_roles)}")
            
            raise PermissionDenied(msg)
        return wrapper
    return decorator


def has_permission(permission_name):
    """
    Decorator to check if user has a specific permission.
    
    Usage:
        @has_permission('membership.add_member')
        def my_view(request):
            ...
    """
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                raise PermissionDenied(_("You must be logged in to access this page."))
            
            if request.user.has_permission(permission_name):
                return view_func(request, *args, **kwargs)
            
            raise PermissionDenied(
                _(f"You don't have permission to perform this action.")
            )
        return wrapper
    return decorator


def has_any_permission(*permission_names):
    """
    Decorator to check if user has any of the specified permissions.
    
    Usage:
        @has_any_permission('membership.add_member', 'membership.change_member')
        def my_view(request):
            ...
    """
    def decorator(view_func):
        @wraps(view_func)
        @login_required
        def wrapper(request, *args, **kwargs):
            if not request.user.is_authenticated:
                raise PermissionDenied(_("You must be logged in to access this page."))
            
            has_perm = any(
                request.user.has_permission(perm) 
                for perm in permission_names
            )
            
            if has_perm:
                return view_func(request, *args, **kwargs)
            
            raise PermissionDenied(
                _(f"You don't have the required permissions.")
            )
        return wrapper
    return decorator


def is_admin(view_func):
    """
    Decorator to check if user is an administrator (any admin level).
    """
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            raise PermissionDenied(_("You must be logged in to access this page."))
        
        admin_roles = ['Administrator']
        if request.user.has_any_role(*admin_roles):
            return view_func(request, *args, **kwargs)
        
        raise PermissionDenied(
            _("You must be an Administrator to access this page.")
        )
    return wrapper


def is_superuser_only(view_func):
    """
    Decorator to check if user is a superuser.
    """
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            raise PermissionDenied(_("You must be logged in to access this page."))
        
        if request.user.is_superuser:
            return view_func(request, *args, **kwargs)
        
        raise PermissionDenied(
            _("Only superusers can access this page.")
        )
    return wrapper


class role_required:
    """
    Class-based decorator for role checking.
    
    Usage:
        @method_decorator(role_required('Administrator'), name='dispatch')
        class MyView(View):
            ...
    """
    def __init__(self, role_name):
        self.role_name = role_name
    
    def __call__(self, view_func):
        return has_role(self.role_name)(view_func)


class permission_required:
    """
    Class-based decorator for permission checking.
    
    Usage:
        @method_decorator(permission_required('membership.add_member'), name='dispatch')
        class MyView(View):
            ...
    """
    def __init__(self, permission_name):
        self.permission_name = permission_name
    
    def __call__(self, view_func):
        return has_permission(self.permission_name)(view_func)

