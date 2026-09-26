from django.urls import path, include

urlpatterns = [
    path("records/", include("records.urls")),
]
