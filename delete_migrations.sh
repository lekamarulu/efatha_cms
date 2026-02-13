#!/bin/bash

# Script to delete all app migrations
# This script removes all migration files from all Django apps while preserving the __init__.py files

set -e

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
APPS_DIR="$PROJECT_ROOT/apps"

# Color output for better readability
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}=== Deleting all Django app migrations ===${NC}"
echo ""

# Array of apps to process
APPS=("asset" "auth" "finance" "global_setup" "membership")

for app in "${APPS[@]}"; do
    migrations_path="$APPS_DIR/$app/migrations"
    
    if [ -d "$migrations_path" ]; then
        echo -e "${YELLOW}Processing $app...${NC}"
        
        # Find and delete all migration files except __init__.py
        if find "$migrations_path" -type f -name "*.py" ! -name "__init__.py" -delete; then
            echo -e "${GREEN}✓ Deleted migration files from $app${NC}"
        else
            echo -e "${RED}✗ Error deleting migrations from $app${NC}"
            exit 1
        fi
        
        # Also delete __pycache__ if it exists
        if [ -d "$migrations_path/__pycache__" ]; then
            rm -rf "$migrations_path/__pycache__"
            echo -e "${GREEN}✓ Removed __pycache__ from $app/migrations${NC}"
        fi
    else
        echo -e "${RED}✗ Migrations directory not found: $migrations_path${NC}"
        exit 1
    fi
    
    echo ""
done

echo -e "${GREEN}=== All migrations deleted successfully ===${NC}"
echo ""
echo -e "${YELLOW}Next steps:${NC}"
echo "1. Run: python manage.py makemigrations"
echo "2. Run: python manage.py migrate"
