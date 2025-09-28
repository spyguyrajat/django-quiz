"""
URL configuration for quiz_project project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('q/', include('quiz.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
]
