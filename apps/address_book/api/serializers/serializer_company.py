from django.utils import timezone
from rest_framework import serializers
from apps.address_book.models import Company, Country
from apps.address_book.services.company_service import validate_company_unique
from apps.config.common.global_function import model_validation
from apps.config.common.user import user

class CompanySerializer(serializers.ModelSerializer):
    country = serializers.CharField(
        error_messages={
            "required": "Country can not be blank.",
            "blank": "Country can not be empty.",
        },
    )

    class Meta:
        model = Company
        fields = [
            "name",
            "address",
            "country",
        ]

    def validate(self, attrs):

        country_obj = model_validation(
                Country,
                "Select a valid country.",
                {"reference_id": attrs["country"], "is_delete": False},
            )
        attrs["country"] = country_obj

        validate_company_unique(
            name=attrs["name"],
            country=attrs["country"],
            instance=self.instance,
        )

        # CREATE
        if self.instance is None:
            attrs["created_at"] = timezone.now()
            attrs["created_by"] = user

        # UPDATE
        else:
            attrs["updated_at"] = timezone.now()
            attrs["updated_by"] = user

        return attrs

class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = [
            'reference_id',
            'name'
        ]
        read_only_fields = fields

class CompanyReadOnlySerializer(serializers.ModelSerializer):
    country = CountrySerializer()
    class Meta:
        model = Company
        fields = [
            "reference_id",
            "name",
            "address",
            "country",
        ]
        read_only_fiels = fields
