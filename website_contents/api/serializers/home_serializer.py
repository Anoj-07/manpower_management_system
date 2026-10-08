from django.utils import timezone
from rest_framework import serializers

from website_contents.models import Home
from apps.config.common.user import user


# ----------------------- WRITE SERIALIZER -----------------------
class HomeWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Home
        fields = (
            "title",
            "subtitle",
            "hero_image",
            "description",
            "cta_text",
            "cta_link",
            "is_active",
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


class HomeReadSerializer(serializers.ModelSerializer):
    hero_image = serializers.ImageField(read_only=True)

    class Meta:
        model = Home
        fields = (
            "reference_id",
            "title",
            "subtitle",
            "hero_image",
            "description",
            "cta_text",
            "cta_link",
            "is_active",
        )
        read_only_fields = fields
