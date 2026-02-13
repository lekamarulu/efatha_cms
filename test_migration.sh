#!/bin/bash
# Test the fixed migration

echo "Testing fixed migration..."
echo ""

cd /Users/moses/Projects/EVIX/efatha_cms

# First, let's check current status
echo "1. Current migration status:"
python manage.py showmigrations auth

echo ""
echo "2. Attempting migration..."
python manage.py migrate auth 0001_initial

echo ""
echo "3. Checking if successful..."
python manage.py showmigrations auth

echo ""
echo "✅ Migration test complete!"
