"""
ASGI config for config project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

# Carga la configuracion principal antes de exponer la app ASGI.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

# `application` es el objeto que usan servidores ASGI para levantar Django.
application = get_asgi_application()
