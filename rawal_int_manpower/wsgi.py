"""
WSGI config for rawal_int_manpower project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application
from decouple import config

Mode = config("MODE")

if Mode == "dev":
    os.environ.setdefault(
        "DJANGO_SETTINGS_MODULE", "rawal_int_manpower.settings.dev_settings"
    )
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE", "rawal_int_manpower.settings.pro_settings"
)

application = get_wsgi_application()
