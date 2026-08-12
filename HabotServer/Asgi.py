# Asynchronous Server Gateway Interface Entry Configuration File
import os
from django.core.asgi import get_asgi_application

# Set Default Django Settings Path Environment Variable
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'HabotServer.Settings')

# ASGI Application Server Instance Handler
application = get_asgi_application()
