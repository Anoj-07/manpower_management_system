from django.utils import timezone
from rest_framework import serializers
from apps.records.models import CompanyJob
from apps.address_book.models import Company
from apps.address_book.api.serializers.serializer_company import (
    CompanyReadOnlySerializer,
)
from apps.address_book.services.company_service import validate_company_unique
from apps.config.common.global_function import model_validation
from apps.config.common.user import user


class CompanyJobSerializer(serializers.ModelSerializer):
    company = serializers.CharField(
        required=True, error_messages={"required": "company is required."}
    )

    class Meta:
        model = CompanyJob
        fields = [
            "company",
            "job_title",
            "salary",
            "vacancies",
            "description",
        ]

    def validate(self, attrs):

        company_obj = model_validation(
            Company,
            "Select a valid Company.",
            {"reference_id": attrs["company"], "is_delete": False},
        )
        attrs["company"] = company_obj

        # CREATE
        if self.instance is None:
            attrs["created_at"] = timezone.now()
            attrs["created_by"] = user

        # UPDATE
        else:
            attrs["updated_at"] = timezone.now()
            attrs["updated_by"] = user

        return attrs


class CompanyJobReadOnlySerializer(serializers.ModelSerializer):
    company = CompanyReadOnlySerializer(read_only=True)

    class Meta:
        model = CompanyJob
        fields = [
            "reference_id",
            "company",
            "job_title",
            "salary",
            "vacancies",
            "description",
        ]
        read_only_fields = fields
