from django.db import models
from apps.config.models.common_models import CommonBase


class Company(CommonBase):
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255)

    country = models.ForeignKey(
        "address_book.Country",
        on_delete=models.PROTECT,
    )

    class Meta:
        db_table = "companies"
