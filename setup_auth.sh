#!/bin/bash

# Authentication & RBAC Setup Script
# Run this script to set up the authentication module

set -e  # Exit on error

echo "=========================================="
echo "  Authentication & RBAC Setup Script"
echo "=========================================="
echo ""

# Change to project directory
cd "$(dirname "$0")"

# Check if virtual environment is activated
if [ -z "$VIRTUAL_ENV" ]; then
    echo "Warning: Virtual environment not activated."
    echo "Consider activating it first: source venv/bin/activate"
    echo ""
fi

# Step 1: Create migrations for auth app
echo "Step 1: Creating migrations for auth app..."
python manage.py makemigrations auth
echo "✓ Migrations created"
echo ""

# Step 2: Run migrations
echo "Step 2: Running migrations..."
python manage.py migrate
echo "✓ Migrations applied"
echo ""

# Step 3: Create default roles
echo "Step 3: Creating default roles and permissions..."
python manage.py create_roles
echo "✓ Roles created"
echo ""

# Step 4: Create admin user
echo "Step 4: Creating admin user..."
echo "Note: Run 'python manage.py create_admin' manually"
echo "      to create a custom admin user."
echo ""

# Step 5: Collect static files (optional)
echo "Step 5: Collecting static files (optional)..."
read -p "Do you want to collect static files? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    python manage.py collectstatic --noinput
    echo "✓ Static files collected"
fi
echo ""

# Summary
echo "=========================================="
echo "  Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "  1. Create an admin user:"
echo "     python manage.py create_admin --email admin@efatha.com --password Admin123!"
echo ""
echo "  2. Run the development server:"
echo "     python manage.py runserver"
echo ""
echo "  3. Access the application:"
echo "     - Login: http://localhost:8000/auth/login/"
echo "     - Admin: http://localhost:8000/admin/"
echo ""

