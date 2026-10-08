from django.urls import path
from apps.address_book.api.views import view_company, view_country

urlpatterns = [
    path(
        "companies/", view_company.CompanyApiView.as_view(), name="company-list-create"
    ),
    path(
        "companies/<uuid:pk>/",
        view_company.CompanyDetailApiView.as_view(),
        name="company-get-update-delete-by-id",
    ),
    path(
        "countries/", view_country.CountryListApiView.as_view(), name="list-countries"
    ),
]
