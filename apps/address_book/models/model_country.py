from django.db import models
from apps.config.models.common_models import CommonBase


class Country(CommonBase):
    name = models.CharField(max_length=200, help_text="Country name")
    iso_code = models.CharField(
        max_length=10, help_text="ISO alpha-2 country code (e.g. NP, US)"
    )

    dial_code = models.CharField(
        max_length=10,
        blank=True,
        null=True,
        help_text="International dialing code (e.g. +977)",
    )
    phone_regex = models.CharField(
        max_length=150,
        blank=True,
        null=True,
        help_text="Regex for validating mobile numbers",
    )
    id_regex = models.CharField(
        max_length=150,
        blank=True,
        null=True,
        help_text="Regex for validating national ID/PAN number",
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = "country"
