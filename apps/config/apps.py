from django.apps import AppConfig


class ConfigConfig(AppConfig):
    name = "apps.config"


    def ready(self):
        from django.contrib import admin

        admin.site.index_template = "dashboard/index.html"