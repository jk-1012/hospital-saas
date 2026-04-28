# Dockerfile for auth-service

FROM python:3.11

# Set the working directory
WORKDIR /app

# Copy requirements file and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the project files
COPY . .

# Run migrations
RUN python manage.py migrate

# Start the server
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app.wsgi:application"]