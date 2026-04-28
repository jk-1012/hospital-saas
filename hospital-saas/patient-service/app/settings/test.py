# test.py

import os
from pathlib import Path
from .base import *

# Set the environment to testing
DEBUG = True

# Database configuration
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.getenv('TEST_DB_NAME', 'test_db'),
        'USER': os.getenv('TEST_DB_USER', 'test_user'),
        'PASSWORD': os.getenv('TEST_DB_PASSWORD', 'test_password'),
        'HOST': os.getenv('TEST_DB_HOST', 'localhost'),
        'PORT': os.getenv('TEST_DB_PORT', '5432'),
    }
}

# Static files (CSS, JavaScript, Images)
STATIC_URL = '/static/'

# Media files
MEDIA_URL = '/media/'

# Test runner
TEST_RUNNER = 'django.test.runner.DiscoverRunner'

# Additional settings for testing can be added here
# For example, you can configure logging or other test-specific settings.