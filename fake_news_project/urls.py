from django.contrib import admin
from django.urls import path, include  # include is required to connect app URLs

urlpatterns = [
    path('admin/', admin.site.urls),      # default Django admin
    path('', include('detector.urls')),   # connect detector app URLs to root
]
