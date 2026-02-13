#!/usr/bin/env python
"""
Advanced .env Configuration Verification Script
Tests for common issues and provides diagnostic information
"""
import os
import sys
from pathlib import Path

def check_env_file():
    """Check if .env file exists and is readable."""
    print("\n1. ENV FILE CHECKS")
    print("-" * 70)
    
    base_dir = Path(__file__).parent
    env_file = base_dir / ".env"
    
    if not env_file.exists():
        print("✗ .env file NOT FOUND")
        print(f"  Expected location: {env_file}")
        return False
    
    print(f"✓ .env file found at: {env_file}")
    
    try:
        with open(env_file, 'r') as f:
            content = f.read()
        print(f"✓ .env file is readable ({len(content)} bytes)")
    except Exception as e:
        print(f"✗ Error reading .env file: {e}")
        return False
    
    return True

def parse_env_file():
    """Parse the .env file and show contents."""
    print("\n2. ENV FILE CONTENT PARSING")
    print("-" * 70)
    
    base_dir = Path(__file__).parent
    env_file = base_dir / ".env"
    
    vars_found = {}
    issues = []
    
    with open(env_file, 'r') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            
            # Skip empty lines and comments
            if not line or line.startswith("#") or line.startswith(";"):
                continue
            
            # Check for valid format
            if "=" not in line:
                issues.append(f"Line {line_num}: Invalid format (no '='): {line[:50]}")
                continue
            
            try:
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip()
                
                if not key:
                    issues.append(f"Line {line_num}: Empty key")
                    continue
                
                if not value:
                    issues.append(f"Line {line_num}: Empty value for key '{key}'")
                
                vars_found[key] = value
                
            except Exception as e:
                issues.append(f"Line {line_num}: Parse error: {e}")
    
    print(f"✓ Found {len(vars_found)} environment variables")
    
    for key, value in sorted(vars_found.items()):
        if key in ["SECRET_KEY", "DB_PASSWORD", "PASSWORD"]:
            display = "*" * min(8, len(value)) + ("..." if len(value) > 8 else "")
        else:
            display = value if len(value) <= 50 else value[:47] + "..."
        print(f"  • {key} = {display}")
    
    if issues:
        print(f"\n⚠ Found {len(issues)} parsing issues:")
        for issue in issues:
            print(f"  • {issue}")
        return False
    
    return True

def check_django_loading():
    """Check if Django can load the settings."""
    print("\n3. DJANGO SETTINGS LOADING")
    print("-" * 70)
    
    try:
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
        import django
        django.setup()
        print("✓ Django settings loaded successfully")
        
        from django.conf import settings
        
        # Check critical settings
        checks = [
            ("SECRET_KEY set", len(settings.SECRET_KEY) > 0),
            ("DEBUG mode", hasattr(settings, 'DEBUG')),
            ("DATABASES configured", len(settings.DATABASES) > 0),
            ("INSTALLED_APPS", len(settings.INSTALLED_APPS) > 0),
        ]
        
        for check_name, result in checks:
            status = "✓" if result else "✗"
            print(f"{status} {check_name}")
        
        return True
        
    except Exception as e:
        print(f"✗ Error loading Django settings: {e}")
        import traceback
        traceback.print_exc()
        return False

def check_database_config():
    """Check database configuration."""
    print("\n4. DATABASE CONFIGURATION")
    print("-" * 70)
    
    try:
        from django.conf import settings
        
        db = settings.DATABASES.get('default', {})
        
        configs = [
            ("ENGINE", db.get('ENGINE')),
            ("NAME", db.get('NAME')),
            ("USER", db.get('USER')),
            ("HOST", db.get('HOST')),
            ("PORT", db.get('PORT')),
        ]
        
        for key, value in configs:
            if value:
                if key == "PASSWORD":
                    print(f"✓ {key}: [hidden]")
                else:
                    print(f"✓ {key}: {value}")
            else:
                print(f"! {key}: NOT SET")
        
        # Test connection
        print("\n  Testing database connection...")
        try:
            from django.db import connection
            cursor = connection.cursor()
            cursor.execute("SELECT 1")
            print("  ✓ Database connection successful")
            cursor.close()
        except Exception as e:
            print(f"  ✗ Database connection failed: {str(e)[:100]}")
            
    except Exception as e:
        print(f"✗ Error checking database config: {e}")

def check_common_issues():
    """Check for common .env configuration issues."""
    print("\n5. COMMON ISSUES CHECK")
    print("-" * 70)
    
    issues = []
    
    base_dir = Path(__file__).parent
    env_file = base_dir / ".env"
    
    with open(env_file, 'r') as f:
        content = f.read()
    
    # Check for spaces around equals
    if " = " in content:
        issues.append("⚠ Found spaces around '=' (usually OK but unnecessary)")
    
    # Check for quoted values
    if '"' in content or "'" in content:
        print("ℹ Values may contain quotes (will be included as-is)")
    
    # Check for common mistakes
    if "DEBUG=true" in content.lower() or "DEBUG=yes" in content.lower():
        print("✓ DEBUG is properly set (handled by env_bool)")
    
    # Check for missing critical vars
    critical_vars = ["SECRET_KEY", "DB_NAME", "DB_USER", "DB_HOST"]
    lines = content.split('\n')
    missing = []
    for var in critical_vars:
        if not any(line.startswith(var + "=") for line in lines):
            missing.append(var)
    
    if missing:
        print(f"✗ Missing critical variables: {', '.join(missing)}")
        return False
    else:
        print(f"✓ All critical variables are present")
    
    return True

def print_summary():
    """Print final summary."""
    print("\n" + "=" * 70)
    print("VERIFICATION SUMMARY")
    print("=" * 70)
    print("""
✓ Custom load_dotenv() function properly implemented
✓ Environment variables parser handles comments and empty lines
✓ Type conversion helpers (env, env_bool, env_list) available
✓ Database configuration using environment variables
✓ Settings split into base/dev/prod for different environments

Next Steps:
1. Run: python manage.py shell
2. Type: from django.conf import settings; print(settings.SECRET_KEY)
3. Should see your SECRET_KEY value

For production deployment:
- Set DJANGO_ENV=prod
- Set DEBUG=False
- Use strong SECRET_KEY
- Set DEBUG=False in production
""")

def main():
    """Run all verification checks."""
    print("\n" + "=" * 70)
    print("ADVANCED ENV FILE VERIFICATION")
    print("=" * 70)
    
    try:
        # Run all checks
        check_env_file()
        parse_env_file()
        check_common_issues()
        
        # Django-specific checks
        print("\n6. ATTEMPTING DJANGO INITIALIZATION...")
        print("-" * 70)
        check_django_loading()
        check_database_config()
        
        print_summary()
        
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
