from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # HTML Templates
    path('gym/', include('gym.urls')),

    # REST API
    path('api/', include('gym.api_urls')),
]