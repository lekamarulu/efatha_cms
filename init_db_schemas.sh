#!/bin/bash
# Script to initialize the database with proper schema setup

# First, make sure the public schema exists
psql -U "${DB_USER:-postgres}" -h "${DB_HOST:-localhost}" -p "${DB_PORT:-5432}" -d "${DB_NAME:-efatha_db}" <<EOF
-- Create public schema if it doesn't exist
CREATE SCHEMA IF NOT EXISTS public;

-- Create other schemas if they don't exist
CREATE SCHEMA IF NOT EXISTS lookup;
CREATE SCHEMA IF NOT EXISTS membership;
CREATE SCHEMA IF NOT EXISTS assets;
CREATE SCHEMA IF NOT EXISTS accounting;

-- Grant permissions on public schema
GRANT ALL ON SCHEMA public TO "${DB_USER:-postgres}";
GRANT ALL ON SCHEMA lookup TO "${DB_USER:-postgres}";
GRANT ALL ON SCHEMA membership TO "${DB_USER:-postgres}";
GRANT ALL ON SCHEMA assets TO "${DB_USER:-postgres}";
GRANT ALL ON SCHEMA accounting TO "${DB_USER:-postgres}";

-- Set search_path for the user
ALTER USER "${DB_USER:-postgres}" SET search_path TO public,lookup,membership,assets,accounting;
EOF

echo "Database schema initialization complete!"
