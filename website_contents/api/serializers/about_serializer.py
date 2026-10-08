from django.utils import timezone
from rest_framework import serializers

from website_contents.models import About
from apps.config.common.user import user


# ----------------------- WRITE SERIALIZER -----------------------
class AboutWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = About
        fields = (
            "title",
            "subtitle",
            "content",
            "image",
            "order",
        )

    def validate_title(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Title is required.")
        return value.strip()

    def validate(self, attrs):
        request = self.context.get("request")

        # CREATE
        if self.instance is None:
            attrs["created_at"] = timezone.now()
            attrs["created_by"] = user
        # UPDATE
        else:
            attrs["updated_at"] = timezone.now()
            attrs["updated_by"] = user

        return attrs


class AboutReadSerializer(serializers.ModelSerializer):

    class Meta:
        model = About
        fields = (
            "reference_id",
            "title",
            "subtitle",
            "content",
            "image",
            "order",
        )
        read_only_fields = fields
