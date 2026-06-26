"""
URL configuration for project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/pt-br/6.0/topics/http/urls/
"""
from django.contrib import admin
from django.contrib.auth.decorators import login_not_required  # type: ignore
from django.http import JsonResponse
from django.urls import include, path

urlpatterns = [
    # Base
    path('admin/', admin.site.urls),
    # path('auth/', include('django.contrib.auth.urls')),
    # Libs
    # Apps
    path("health/", login_not_required(lambda _: JsonResponse({'status': 'ok'})), name="healthcheck"),
    path('manager/', include('apps.manager.urls')),
]
