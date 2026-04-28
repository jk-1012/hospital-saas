#!/bin/sh

# Wait for the database to be ready
./wait-for-db.sh

# Run migrations
python manage.py migrate

# Collect static files
python manage.py collectstatic --noinput

# Start the application using Gunicorn
exec gunicorn api_gateway.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 3 \
    --timeout 30 \
    --log-level info \
    --access-logfile - \
    --error-logfile -