from rest_framework import serializers
from apps.address_book.models.model_country import Country


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = [
            "reference_id",
            "name",
            "iso_code",
            "dial_code",
            "phone_regex",
        ]
        read_only_fields = fields
