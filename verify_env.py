#!/usr/bin/env python
"""
Script to verify if .env variables are loaded correctly in Django settings.
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.conf import settings

def verify_env():
    """Verify that environment variables are loaded correctly."""
    print("\n" + "="*70)
    print("ENV VARIABLES VERIFICATION REPORT")
    print("="*70 + "\n")
    
    # Check if .env file exists
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    print(f"✓ .env file exists: {os.path.exists(env_path)}")
    if os.path.exists(env_path):
        print(f"  Location: {env_path}")
    print()
    
    # Django Settings
    print("DJANGO SETTINGS:")
    print("-" * 70)
    settings_info = [
        ("SECRET_KEY", settings.SECRET_KEY, "Set (hidden for security)"),
        ("DEBUG", settings.DEBUG, settings.DEBUG),
        ("ALLOWED_HOSTS", settings.ALLOWED_HOSTS, settings.ALLOWED_HOSTS),
        ("ENVIRONMENT", getattr(settings, 'ENVIRONMENT', 'N/A'), getattr(settings, 'ENVIRONMENT', 'N/A')),
    ]
    
    for key, value, display in settings_info:
        status = "✓" if value else "✗"
        print(f"{status} {key}: {display}")
    print()
    
    # Database Settings
    print("DATABASE CONFIGURATION:")
    print("-" * 70)
    db_config = settings.DATABASES.get('default', {})
    db_info = [
        ("Engine", db_config.get('ENGINE', 'N/A')),
        ("Database Name", db_config.get('NAME', 'N/A')),
        ("User", db_config.get('USER', 'N/A')),
        ("Host", db_config.get('HOST', 'N/A')),
        ("Port", db_config.get('PORT', 'N/A')),
        ("Search Path", db_config.get('OPTIONS', {}).get('options', 'N/A')),
    ]
    
    for key, value in db_info:
        status = "✓" if value and value != 'N/A' else "!"
        print(f"{status} {key}: {value}")
    print()
    
    # Environment Variables from .env
    print("ENVIRONMENT VARIABLES LOADED FROM .env:")
    print("-" * 70)
    expected_vars = [
        "SECRET_KEY",
        "DEBUG",
        "ALLOWED_HOSTS",
        "DB_ENGINE",
        "DB_NAME",
        "DB_USER",
        "DB_PASSWORD",
        "DB_HOST",
        "DB_PORT",
        "DB_SCHEMA",
    ]
    
    for var in expected_vars:
        value = os.environ.get(var)
        if value:
            if var == "DB_PASSWORD":
                display = "*" * len(value)
            elif var == "SECRET_KEY":
                display = value[:20] + "..."
            else:
                display = value
            print(f"✓ {var}: {display}")
        else:
            print(f"✗ {var}: NOT SET")
    print()
    
    # Verify Database Connection
    print("DATABASE CONNECTION TEST:")
    print("-" * 70)
    try:
        from django.db import connection
        cursor = connection.cursor()
        cursor.execute("SELECT 1")
        print("✓ Database connection successful")
        cursor.close()
    except Exception as e:
        print(f"✗ Database connection failed: {str(e)}")
    print()
    
    # Additional Info
    print("ADDITIONAL SETTINGS:")
    print("-" * 70)
    additional_info = [
        ("INSTALLED_APPS count", len(settings.INSTALLED_APPS)),
        ("MIDDLEWARE count", len(settings.MIDDLEWARE)),
        ("STATIC_URL", settings.STATIC_URL),
        ("MEDIA_URL", settings.MEDIA_URL),
        ("LOGIN_URL", settings.LOGIN_URL),
        ("AUTH_USER_MODEL", settings.AUTH_USER_MODEL),
    ]
    
    for key, value in additional_info:
        print(f"✓ {key}: {value}")
    print()
    
    print("="*70)
    print("VERIFICATION COMPLETE")
    print("="*70 + "\n")

if __name__ == "__main__":
    verify_env()
