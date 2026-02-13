"""
Authentication Views
Login, Logout, Registration, Password Management
"""
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, get_user_model
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView, PasswordResetView, PasswordResetDoneView, PasswordResetConfirmView, PasswordResetCompleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, TemplateView, UpdateView, DetailView, ListView, DeleteView, FormView
from django.urls import reverse_lazy, reverse
from django.contrib import messages
from django.utils.translation import gettext_lazy as _
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q

from .forms import (
    CustomAuthenticationForm,
    UserRegistrationForm,
    UserProfileForm,
    UserManagementCreateForm,
    UserManagementUpdateForm,
    RoleAssignmentForm,
)
from .models import User, RoleAssignment, Role
from .mixins import RoleRequiredMixin, AdminRequiredMixin

UserModel = get_user_model()


class LoginView(LoginView):
    """
    Custom login view with branded template.
    """
    template_name = 'auth/login.html'
    authentication_form = CustomAuthenticationForm
    redirect_authenticated_user = True
    
    def get_success_url(self):
        """Redirect to the home page after successful login."""
        next_url = self.request.GET.get('next')
        if next_url:
            return next_url
        return reverse_lazy('index')
    
    def form_valid(self, form):
        """Handle successful form submission."""
        remember_me = form.cleaned_data.get('remember_me', False)
        if remember_me:
            # Set session to expire in 2 weeks (default)
            self.request.session.set_expiry(60 * 60 * 24 * 14)
        else:
            # Session expires on browser close
            self.request.session.set_expiry(0)
        
        login(self.request, form.get_user())
        messages.success(
            self.request,
            _(f"Welcome back, {self.request.user.get_short_name() or self.request.user.email}!")
        )
        return redirect(self.get_success_url())
    
    def form_invalid(self, form):
        """Handle invalid form submission."""
        messages.error(
            self.request,
            _("Please correct the errors below and try again.")
        )
        return super().form_invalid(form)
    
    def get_context_data(self, **kwargs):
        """Add extra context to the template."""
        context = super().get_context_data(**kwargs)
        context['title'] = _("Sign In")
        return context


class LogoutView(LogoutView):
    """
    Custom logout view.
    """
    next_page = reverse_lazy('auth:login')
    
    def dispatch(self, request, *args, **kwargs):
        """Handle logout and show message."""
        if request.user.is_authenticated:
            messages.info(
                request,
                _("You have been successfully logged out.")
            )
        return super().dispatch(request, *args, **kwargs)


class UserRegistrationView(CreateView):
    """
    User registration view.
    """
    template_name = 'auth/register.html'
    form_class = UserRegistrationForm
    success_url = reverse_lazy('auth:login')
    
    def get_context_data(self, **kwargs):
        """Add extra context to the template."""
        context = super().get_context_data(**kwargs)
        context['title'] = _("Sign Up")
        return context
    
    def form_valid(self, form):
        """Handle successful registration."""
        with transaction.atomic():
            user = form.save(commit=False)
            user.is_active = True
            user.save()
            
            # Assign default 'Member' role
            try:
                member_role = Role.objects.get(name='Member')
                RoleAssignment.objects.create(
                    user=user,
                    role=member_role,
                    assigned_by=None  # Self-registration
                )
            except Role.DoesNotExist:
                pass  # Role will be created later
        
        messages.success(
            self.request,
            _("Your account has been created successfully. Please log in.")
        )
        return redirect(self.success_url)
    
    def form_invalid(self, form):
        """Handle invalid form submission."""
        messages.error(
            self.request,
            _("Please correct the errors below and try again.")
        )
        return super().form_invalid(form)


class UserProfileView(LoginRequiredMixin, UpdateView):
    """
    User profile view - shows and edits user profile.
    """
    template_name = 'auth/profile.html'
    form_class = UserProfileForm
    success_url = reverse_lazy('auth:profile')
    
    def get_object(self, queryset=None):
        """Get the current user's profile."""
        return self.request.user
    
    def get_context_data(self, **kwargs):
        """Add extra context to the template."""
        context = super().get_context_data(**kwargs)
        context['title'] = _("My Profile")
        
        # Add user's roles
        context['user_roles'] = self.request.user.get_all_roles()
        context['primary_role'] = self.request.user.get_primary_role()
        
        # Add member info if linked
        context['member'] = self.request.user.member
        
        return context
    
    def form_valid(self, form):
        """Handle successful profile update."""
        messages.success(
            self.request,
            _("Your profile has been updated successfully.")
        )
        return super().form_valid(form)


class UserPasswordChangeView(LoginRequiredMixin, PasswordChangeView):
    """
    Password change view.
    """
    template_name = 'auth/password_change.html'
    success_url = reverse_lazy('auth:password_change_done')
    
    def get_context_data(self, **kwargs):
        """Add extra context to the template."""
        context = super().get_context_data(**kwargs)
        context['title'] = _("Change Password")
        return context
    
    def form_valid(self, form):
        """Handle successful password change."""
        messages.success(
            self.request,
            _("Your password has been changed successfully.")
        )
        return super().form_valid(form)


class PasswordChangeDoneView(LoginRequiredMixin, TemplateView):
    """
    Password change done confirmation view.
    """
    template_name = 'auth/password_change_done.html'
    
    def get_context_data(self, **kwargs):
        """Add extra context to the template."""
        context = super().get_context_data(**kwargs)
        context['title'] = _("Password Changed")
        return context


class PasswordResetView(PasswordResetView):
    """
    Password reset view - sends reset email.
    """
    template_name = 'auth/password_reset.html'
    email_template_name = 'auth/password_reset_email.html'
    subject_template_name = 'auth/password_reset_subject.txt'
    success_url = reverse_lazy('auth:password_reset_done')
    
    def get_context_data(self, **kwargs):
        """Add extra context to the template."""
        context = super().get_context_data(**kwargs)
        context['title'] = _("Reset Password")
        return context


class PasswordResetDoneView(PasswordResetDoneView):
    """
    Password reset done confirmation view.
    """
    template_name = 'auth/password_reset_done.html'
    
    def get_context_data(self, **kwargs):
        """Add extra context to the template."""
        context = super().get_context_data(**kwargs)
        context['title'] = _("Password Reset Sent")
        return context


class PasswordResetConfirmView(PasswordResetConfirmView):
    """
    Password reset confirmation view - set new password.
    """
    template_name = 'auth/password_reset_confirm.html'
    success_url = reverse_lazy('auth:password_reset_complete')
    
    def get_context_data(self, **kwargs):
        """Add extra context to the template."""
        context = super().get_context_data(**kwargs)
        context['title'] = _("Set New Password")
        return context


class PasswordResetCompleteView(PasswordResetCompleteView):
    """
    Password reset complete view.
    """
    template_name = 'auth/password_reset_complete.html'
    
    def get_context_data(self, **kwargs):
        """Add extra context to the template."""
        context = super().get_context_data(**kwargs)
        context['title'] = _("Password Reset Complete")
        return context


class AccessDeniedView(TemplateView):
    """
    Access denied page for permission errors.
    """
    template_name = 'auth/access_denied.html'
    
    def get_context_data(self, **kwargs):
        """Add extra context to the template."""
        context = super().get_context_data(**kwargs)
        context['title'] = _("Access Denied")
        return context


class UserListView(AdminRequiredMixin, ListView):
    template_name = "auth/user_list.html"
    model = User
    context_object_name = "users"
    paginate_by = 20
    ordering = ["-date_joined"]

    def get_queryset(self):
        queryset = super().get_queryset().prefetch_related("roles", "roleassignment_set__role")
        search = self.request.GET.get("search", "").strip()
        if search:
            queryset = queryset.filter(
                Q(email__icontains=search)
                | Q(username__icontains=search)
                | Q(first_name__icontains=search)
                | Q(last_name__icontains=search)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = _("User Management")
        context["search_query"] = self.request.GET.get("search", "").strip()
        return context


class UserCreateView(AdminRequiredMixin, CreateView):
    template_name = "auth/user_form.html"
    form_class = UserManagementCreateForm
    success_url = reverse_lazy("auth:user-list")

    def form_valid(self, form):
        user = form.save(commit=False)
        user.set_password(form.cleaned_data["password"])
        user.save()
        messages.success(self.request, _("User created successfully."))
        return redirect(self.success_url)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = _("Create User")
        context["action"] = _("Create")
        return context


class UserUpdateView(AdminRequiredMixin, UpdateView):
    template_name = "auth/user_form.html"
    model = User
    form_class = UserManagementUpdateForm
    success_url = reverse_lazy("auth:user-list")

    def form_valid(self, form):
        messages.success(self.request, _("User updated successfully."))
        return super().form_valid(form)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["title"] = _("Edit User")
        context["action"] = _("Update")
        return context


class UserDeleteView(AdminRequiredMixin, DeleteView):
    model = User
    template_name = "auth/user_confirm_delete.html"
    success_url = reverse_lazy("auth:user-list")

    def form_valid(self, form):
        messages.success(self.request, _("User deleted successfully."))
        return super().form_valid(form)


class UserRoleManageView(AdminRequiredMixin, DetailView, FormView):
    template_name = "auth/user_roles.html"
    model = User
    form_class = RoleAssignmentForm

    def get_success_url(self):
        return reverse("auth:user-roles", kwargs={"pk": self.object.pk})

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["form"] = kwargs.get("form") or self.get_form()
        context["title"] = _("Manage User Roles")
        context["assignments"] = (
            RoleAssignment.objects.filter(user=self.object)
            .select_related("role", "branch", "assigned_by")
            .order_by("-assigned_at")
        )
        return context

    def get(self, request, *args, **kwargs):
        self.object = self.get_object()
        return self.render_to_response(self.get_context_data())

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        if "delete_assignment" in request.POST:
            assignment_id = request.POST.get("delete_assignment")
            RoleAssignment.objects.filter(id=assignment_id, user=self.object).delete()
            messages.success(request, _("Role assignment removed successfully."))
            return redirect(self.get_success_url())

        form = self.get_form()
        if form.is_valid():
            assignment, created = RoleAssignment.objects.get_or_create(
                user=self.object,
                role=form.cleaned_data["role"],
                branch=form.cleaned_data["branch"],
                defaults={
                    "assigned_by": request.user,
                    "expires_at": form.cleaned_data["expires_at"],
                    "is_active": form.cleaned_data["is_active"],
                },
            )
            if not created:
                assignment.expires_at = form.cleaned_data["expires_at"]
                assignment.is_active = form.cleaned_data["is_active"]
                assignment.assigned_by = request.user
                assignment.save(update_fields=["expires_at", "is_active", "assigned_by"])
            messages.success(request, _("Role assignment saved successfully."))
            return redirect(self.get_success_url())
        return self.render_to_response(self.get_context_data(form=form))
