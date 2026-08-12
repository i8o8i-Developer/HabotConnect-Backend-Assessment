# Root URL Routing Configuration Dispatcher For HabotServer System
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Admin Interface Route Path
    path('admin/', admin.site.urls),
    # Business Logic API Routing Endpoint Integration
    path('api/v1/', include('LsaApp.Urls')),
]
