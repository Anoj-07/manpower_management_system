"""
ASGI config for rawal_int_manpower project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

from decouple import config

Mode = config("MODE")

if Mode == "dev":
    os.environ.setdefault(
        "DJANGO_SETTINGS_MODULE", "rawal_int_manpower.settings.dev_settings"
    )
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE", "rawal_int_manpower.settings.pro_settings"
)

application = get_asgi_application()
