"""
URL configuration for config project.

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

# Este archivo define las rutas principales del proyecto.
# Cada path conecta una URL con una vista de la app principal.
urlpatterns = [
    # Panel de administracion de Django.
    path('admin/', admin.site.urls),
    # Pagina inicial: muestra el listado de siniestros y sus filtros.
    path('', lista_siniestros, name='lista_siniestros'),
    # Formulario para crear una nueva denuncia.
    path('nuevo/', views.crear_siniestro, name='crear_siniestro'),
    # Formulario para editar un siniestro existente segun su id.
    path('editar/<int:id>/', views.editar_siniestro, name='editar_siniestro'),
]
