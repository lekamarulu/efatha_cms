"""
Authentication Context Processors
Add user and role information to all templates
"""
from django.utils.translation import gettext_lazy as _


def auth_context(request):
    """
    Add authentication-related context to all templates.
    """
    context = {
        'user': request.user if request.user.is_authenticated else None,
    }
    
    if request.user.is_authenticated:
        # Add role information
        context['user_roles'] = request.user.get_all_roles()
        context['primary_role'] = request.user.get_primary_role()
        context['user_permissions'] = list(request.user.get_all_permissions())
        
        # Check various role levels for template conditionals
        context['is_admin'] = request.user.has_role('Administrator') or request.user.is_superuser
        context['is_pastor'] = request.user.has_role('Pastor/Leader')
        context['is_finance'] = request.user.has_role('Finance Team')
        context['is_secretary'] = request.user.has_role('Secretary/Clerk')
        context['is_dept_leader'] = request.user.has_role('Department Leader')
        context['is_member'] = request.user.has_role('Member')
        
        # Add member info if linked
        context['member_profile'] = getattr(request.user, 'member', None)
        
        # Add login timestamp for welcome message
        context['show_welcome'] = True
    
    return context

