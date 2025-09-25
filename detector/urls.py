from django.urls import path
from . import views

urlpatterns = [
    path('', views.detect_news, name='detect_news'),  # root URL for this app
]

