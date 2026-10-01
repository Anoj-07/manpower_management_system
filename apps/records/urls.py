from django.urls import path
from apps.records.api.views import company_job_view

urlpatterns = [
    path(
        "company-jobs/",
        company_job_view.CompanyJobApiView.as_view(),
        name="get-list-company-jobs",
    ),
    path(
        "company-jobs/<uuid:pk>/",
        company_job_view.CompanyJobDetailApiView.as_view(),
        name="get-update-delete-company-jobs",
    ),
]
