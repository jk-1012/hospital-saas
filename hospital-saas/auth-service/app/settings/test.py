# The contents of the file /hospital-saas/hospital-saas/auth-service/app/settings/test.py

import os
from .base import *

# Test settings
DEBUG = True

# Database configuration
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('DB_NAME', 'your_db_name'),
        'USER': os.getenv('DB_USER', 'your_db_user'),
        'PASSWORD': os.getenv('DB_PASSWORD', 'your_db_password'),
        'HOST': os.getenv('DB_HOST', 'localhost'),
        'PORT': os.getenv('DB_PORT', '5432'),
    }
}

# Tenant middleware
MIDDLEWARE += [
    'django_tenants.middleware.TenantMiddleware',
]

# Add any additional test-specific settings here
# For example, you can configure test runners, logging, etc.