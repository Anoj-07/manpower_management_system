from django.urls import path, include

urlpatterns = [
    path("records/", include("apps.records.urls")),
]
