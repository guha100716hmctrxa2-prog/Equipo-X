"""
URL configuration for Proyecto_SR project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from Equipo_X import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('Inicio_Sesion/', views.Iniciar_Sesion, name='login'),
    path('', views.Inicio, name='inicio'),
    path('Panel_Principal_U/', views.Panel_Principal_U, name='Panel_Principal_U'),
    path('Panel_Principal_P/', views.Panel_Principal_P, name='Panel_Principal_P'),
    path('Perfil/', views.Perfil, name='perfil'),
    path('Registro/', views.Registro, name='registro'),
    path('Reportar_Consultar/', views.Reportar_consultar, name='reportar_consultar'),
    path('Reportes/', views.Reportes, name='reportes'),
    path('Reportes_A/', views.Reportes_A, name='reportes_a'),
    path('Servicios/', views.Servicios, name='servicios'),
    path('Sugerencias/', views.Sugerencias, name='sugerencias'),
    path('Usuarios/', views.Usuarios, name='usuarios'),
]