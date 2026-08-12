# Web Server Gateway Interface Entry Configuration File
import os
from django.core.wsgi import get_wsgi_application

# Set Default Django Settings Path Environment Variable
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'HabotServer.Settings')

# WSGI Application Server Instance Handler
application = get_wsgi_application()
