"""
URL configuration for helloworld project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from principal import views
from principal.views import home, lista_siniestros, crear_siniestro, editar_siniestro

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lista_siniestros, name='lista_siniestros'),
    path('nuevo/', views.crear_siniestro, name='crear_siniestro'),
    path('editar/<int:id>/', views.editar_siniestro, name='editar_siniestro'),
]
