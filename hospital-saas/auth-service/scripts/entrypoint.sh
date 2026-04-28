#!/bin/sh

# Wait for the database to be ready
./wait-for-db.sh

# Run migrations
python manage.py migrate

# Start the server
exec gunicorn --bind 0.0.0.0:8000 app.wsgi:application