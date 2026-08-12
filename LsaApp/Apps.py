# Django Application Configuration Settings For LsaApp Business Domain
from django.apps import AppConfig

# App Configuration Class For Learning Support Assistant Application Module
class LsaAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'LsaApp'
    verbose_name = 'Learning Support Assistant Service Management System'
