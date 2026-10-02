from rawal_int_manpower.settings.unfold_setting import *

from decouple import config

DEBUG = True
ALLOWED_HOSTS = ["*"]
SECRET_KEY = config("SECRET_KEY")
# CORS SETTINGS
CORS_ORIGIN_ALLOW_ALL = True

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql_psycopg2",
        "NAME": config("DB_NAME"),
        "USER": config("DB_USER"),
        "PASSWORD": config("DB_PASSWORD"),
        "HOST": config("DB_HOST"),
        "PORT": config("DB_PORT"),
    }
}

# SPECTACULAR_SETTINGS = {
#     "TITLE": "E pharma Project",
#     "DESCRIPTION": "E pharma project Version 1.0",
#     "VERSION": "1.0.0",
#     "SERVE_INCLUDE_SCHEMA": False,
#     "SWAGGER_UI_DIST": "SIDECAR",  # shorthand to use the sidecar instead
#     "SWAGGER_UI_FAVICON_HREF": "SIDECAR",
#     "REDOC_DIST": "SIDECAR",
#     # OTHER SETTINGS
# }
