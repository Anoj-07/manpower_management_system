from rest_framework import serializers
from apps.records.models import ClientModel


class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClientModel
        fields = [
            "name",
            "going_country",
            "passport_number",
            "nid_number",
            "citizenship_number",
            "address",
            "profession_going",
            "depature_date",
            "tenure_date",
        ]


class ClientReadOnlySerializer(serializers.ModelSerializer):
    class Meta:
        model = ClientModel
        fields = [
            "reference_id",
            "name",
            "going_country",
            "passport_number",
            "nid_number",
            "citizenship_number",
            "address",
            "profession_going",
            "depature_date",
            "tenure_date",
        ]
        read_only_fields = fields
