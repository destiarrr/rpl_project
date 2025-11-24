"""
URL configuration for rpl_project project.

The `urlpatterns` list routes URLs to views.
"""
from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView

urlpatterns = [
    path('admin/', admin.site.urls),

    # URL untuk aplikasi mahasiswa (CRUD Mahasiswa)
    path('mahasiswa/', include('mahasiswa.urls')),

    # URL untuk autentikasi (login dan logout)
    path('accounts/', include('accounts.urls')),

    path('', RedirectView.as_view(url='/mahasiswa/')),
]
