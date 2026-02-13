"""
Authentication URLs
"""
from django.urls import path
from django.contrib.auth import views as auth_views

from .views import (
    LoginView,
    LogoutView,
    UserRegistrationView,
    UserProfileView,
    UserPasswordChangeView,
    PasswordChangeDoneView,
    PasswordResetView,
    PasswordResetDoneView,
    PasswordResetConfirmView,
    PasswordResetCompleteView,
    AccessDeniedView,
    UserListView,
    UserCreateView,
    UserUpdateView,
    UserDeleteView,
    UserRoleManageView,
)

app_name = 'auth'

urlpatterns = [
    # Login/Logout
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    
    # Registration
    path('register/', UserRegistrationView.as_view(), name='register'),
    
    # Profile
    path('profile/', UserProfileView.as_view(), name='profile'),

    # User management
    path('users/', UserListView.as_view(), name='user-list'),
    path('users/create/', UserCreateView.as_view(), name='user-create'),
    path('users/<uuid:pk>/edit/', UserUpdateView.as_view(), name='user-edit'),
    path('users/<uuid:pk>/delete/', UserDeleteView.as_view(), name='user-delete'),
    path('users/<uuid:pk>/roles/', UserRoleManageView.as_view(), name='user-roles'),
    
    # Password Change
    path('password/change/', UserPasswordChangeView.as_view(), name='password_change'),
    path('password/change/done/', PasswordChangeDoneView.as_view(), name='password_change_done'),
    
    # Password Reset
    path('password/reset/', PasswordResetView.as_view(), name='password_reset'),
    path('password/reset/done/', PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('password/reset/<uidb64>/<token>/', PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('password/reset/complete/', PasswordResetCompleteView.as_view(), name='password_reset_complete'),
    
    # Access Denied
    path('access-denied/', AccessDeniedView.as_view(), name='access_denied'),
]
