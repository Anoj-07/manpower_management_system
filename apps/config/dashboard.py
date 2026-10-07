import json

from django.db.models import Count, Sum
from django.db.models.functions import TruncMonth

from apps.address_book.models import Company
from apps.records.models import ClientModel, CompanyJob

PRIMARY = "var(--color-primary-600)"


def _chart(labels, data, label):
    return json.dumps(
        {
            "labels": labels,
            "datasets": [
                {
                    "label": label,
                    "data": data,
                    "backgroundColor": PRIMARY,
                    "borderColor": PRIMARY,
                }
            ],
        }
    )


def dashboard_callback(request, context):
    # Clients per destination country (the "client" field is going_country)
    by_country = (
        ClientModel.objects.values("client__name")
        .annotate(total=Count("id"))
        .order_by("-total")[:10]
    )

    # Departures per month
    by_month = (
        ClientModel.objects.annotate(month=TruncMonth("depature_date"))
        .values("month")
        .annotate(total=Count("id"))
        .order_by("month")
    )

    # Open vacancies per company
    vacancies = (
        CompanyJob.objects.values("company__name")
        .annotate(total=Sum("vacancies"))
        .order_by("-total")[:10]
    )

    context.update(
        {
            "kpis": [
                {"title": "Clients", "value": ClientModel.objects.count()},
                {"title": "Companies", "value": Company.objects.count()},
                {"title": "Jobs", "value": CompanyJob.objects.count()},
                {
                    "title": "Vacancies",
                    "value": CompanyJob.objects.aggregate(t=Sum("vacancies"))["t"] or 0,
                },
            ],
            "clients_by_country": _chart(
                [r["client__name"] for r in by_country],
                [r["total"] for r in by_country],
                "Clients",
            ),
            "departures_by_month": _chart(
                [r["month"].strftime("%b %Y") for r in by_month],
                [r["total"] for r in by_month],
                "Departures",
            ),
            "vacancies_by_company": _chart(
                [r["company__name"] for r in vacancies],
                [r["total"] for r in vacancies],
                "Vacancies",
            ),
        }
    )
    return context
