"""
Authentication Middleware
Role-based access control middleware for URL patterns
"""
from django.urls import resolve, reverse
from django.conf import settings
from django.contrib.auth.middleware import RemoteUserMiddleware
from django.core.exceptions import PermissionDenied
from django.utils.deprecation import MiddlewareMixin
from django.utils.translation import gettext_lazy as _


class RoleAccessMiddleware(MiddlewareMixin):
    """
    Middleware to check role-based access for URL patterns.
    This provides an additional layer of security beyond view-level checks.
    
    Usage:
        Add to MIDDLEWARE in settings.py:
        MIDDLEWARE = [
            ...
            'apps.auth.middleware.RoleAccessMiddleware',
            ...
        ]
    
    Define role requirements in URL patterns:
        path('admin/', admin.site.urls, {'role_required': 'Administrator'}),
    """
    
    # Paths that don't require authentication
    EXEMPT_PATHS = [
        reverse('auth:login'),
        reverse('auth:password_reset'),
        reverse('auth:register'),
        reverse('auth:password_reset_done'),
        reverse('auth:password_reset_complete'),
        reverse('auth:access_denied'),
        '/static/',
        '/media/',
        '/favicon.ico',
    ]
    
    def __init__(self, get_response=None):
        super().__init__(get_response)
        self.get_response = get_response
    
    def __call__(self, request):
        # Skip exempt paths
        if self._is_exempt(request.path):
            return self.get_response(request)
        
        # Skip if user is not authenticated
        if not request.user.is_authenticated:
            # Store the intended URL for redirect after login
            request.session['next'] = request.path
            from django.contrib.auth.views import redirect_to_login
            return redirect_to_login(request.path)
        
        # Get role requirement from URL resolver match
        match = resolve(request.path)
        role_required = match.kwargs.get('role_required', None)
        roles_required = match.kwargs.get('roles_required', None)
        permission_required = match.kwargs.get('permission_required', None)
        
        # Check role requirements
        if role_required:
            if not request.user.has_role(role_required):
                if not request.user.is_superuser:
                    raise PermissionDenied(
                        _(f"You must have the '{role_required}' role to access this page.")
                    )
        
        if roles_required:
            if isinstance(roles_required, (list, tuple)):
                if not request.user.has_any_role(*roles_required):
                    if not request.user.is_superuser:
                        roles_str = ', '.join(roles_required)
                        raise PermissionDenied(
                            _(f"You must have one of these roles: {roles_str}")
                        )
        
        if permission_required:
            if not request.user.has_permission(permission_required):
                if not request.user.is_superuser:
                    raise PermissionDenied(
                        _(f"You don't have permission to access this page.")
                    )
        
        return self.get_response(request)
    
    def _is_exempt(self, path):
        """Check if the path is exempt from authentication."""
        for exempt_path in self.EXEMPT_PATHS:
            if path.startswith(exempt_path):
                return True
        return False


class SessionTimeoutMiddleware(MiddlewareMixin):
    """
    Middleware to handle session timeout based on user activity.
    """
    
    def __init__(self, get_response=None):
        super().__init__(get_response)
        self.get_response = get_response
        self.timeout_seconds = getattr(
            settings, 'SESSION_TIMEOUT_SECONDS', 
            60 * 60 * 2  # Default: 2 hours
        )
    
    def __call__(self, request):
        if request.user.is_authenticated:
            # Check if session has expired
            last_activity = request.session.get('last_activity')
            if last_activity:
                from django.utils import timezone
                elapsed = (timezone.now() - last_activity).total_seconds()
                if elapsed > self.timeout_seconds:
                    # Session expired
                    from django.contrib.auth import logout
                    logout(request)
                    request.session.flush()
                    # Redirect to login with expired message
                    from django.contrib import messages
                    messages.warning(
                        request,
                        _("Your session has expired. Please log in again.")
                    )
                    return redirect('auth:login')
            
            # Update last activity
            from django.utils import timezone
            request.session['last_activity'] = timezone.now()
        
        return self.get_response(request)


class LoginRequiredMiddleware(MiddlewareMixin):
    """
    Simple middleware to enforce login for all non-exempt URLs.
    Alternative to Django's LOGIN_URL setting.
    """
    
    EXEMPT_PATHS = [
        '/static/',
        '/media/',
        '/favicon.ico',
        '/health/',  # Health check endpoint
    ]
    
    def __init__(self, get_response=None):
        super().__init__(get_response)
        self.get_response = get_response
    
    def __call__(self, request):
        # Skip exempt paths
        if self._is_exempt(request.path):
            return self.get_response(request)
        
        # Check if path requires authentication
        if not request.user.is_authenticated:
            # Check if path is a public auth path
            if not request.path.startswith('/auth/'):
                # Store intended URL
                request.session['next'] = request.path
                from django.contrib.auth.views import redirect_to_login
                return redirect_to_login(request.path)
        
        return self.get_response(request)
    
    def _is_exempt(self, path):
        """Check if the path is exempt from authentication."""
        for exempt_path in self.EXEMPT_PATHS:
            if path.startswith(exempt_path):
                return True
        return False

