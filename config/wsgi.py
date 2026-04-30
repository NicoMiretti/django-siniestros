"""
WSGI config for config project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

# Carga la configuracion principal antes de exponer la app WSGI.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# `application` es el objeto que usan servidores WSGI para levantar Django.
application = get_wsgi_application()
