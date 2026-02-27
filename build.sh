#!/usr/bin/env bash
# exit on error
set -o errexit

# Install dependencies
pip install -r requirements.txt

# Collect static files
python manage.py collectstatic --no-input

# Run migrations
python manage.py migrate

# Load student data (optional - comment out if you want to load manually)
python manage.py load_students --no-input 2>/dev/null || echo "Students already loaded or command not available"
