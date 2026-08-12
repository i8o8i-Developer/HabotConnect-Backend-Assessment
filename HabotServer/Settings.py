# Global Django Application Configuration Settings For HabotServer Platform
from pathlib import Path
import os

# Build Absolute Directory Base Path For System Workspace
BASE_DIR = Path(__file__).resolve().parent.parent

# Security Secret Key Environment Configuration
SECRET_KEY = 'Django-Insecure-Habot-Connect-Key-For-Assessment-Evaluation'

# Debug Execution Mode Toggle
DEBUG = True

# Allowed Host Domain Configurations
ALLOWED_HOSTS = ['*']

# Migration Modules Mapping For PascalCase Directory Names
MIGRATION_MODULES = {
    'LsaApp': 'LsaApp.Migrations',
}

# Application Definition Modules Registry
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'LsaApp',
]

# Request Processing Middleware Pipeline
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# Root URL Routing Configuration Dispatcher
ROOT_URLCONF = 'HabotServer.Urls'

# Template Rendering Engine Configuration
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

# Web Server Gateway Interface Specification Application Entry
WSGI_APPLICATION = 'HabotServer.Wsgi.application'

# Database Relational Engine Specification (SQLite Engine Defaults)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'Db.sqlite3',
    }
}

# Password Validation Rules Configuration
AUTH_PASSWORD_VALIDATORS = []

# Internationalization Localization Language Setup
LANGUAGE_CODE = 'en-us'

# System Local Timezone Setting
TIME_ZONE = 'UTC'

# Internationalization Standard Usage Flags
USE_I18N = True
USE_TZ = True

# Static Asset File URL Settings
STATIC_URL = 'static/'

# Primary Key Default Field Auto Field Definition
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Django REST Framework Settings Configuration
REST_FRAMEWORK = {
    'DEFAULT_RENDERER_CLASSES': [
        'rest_framework.renderers.JSONRenderer',
        'rest_framework.renderers.BrowsableAPIRenderer',
    ],
    'DEFAULT_PARSER_CLASSES': [
        'rest_framework.parsers.JSONParser',
    ],
}

# Logging System Setup Configuration
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'VerboseFormatter': {
            'format': '[{asctime}] {levelname} [{name}] {message}',
            'style': '{',
        },
    },
    'handlers': {
        'ConsoleHandler': {
            'class': 'logging.StreamHandler',
            'formatter': 'VerboseFormatter',
        },
    },
    'root': {
        'handlers': ['ConsoleHandler'],
        'level': 'INFO',
    },
}
