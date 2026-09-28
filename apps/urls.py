from django.urls import path, include

urlpatterns = [
    path("books/", include("apps.address_book.urls")),
    path("records/", include("apps.records.urls")),
]
