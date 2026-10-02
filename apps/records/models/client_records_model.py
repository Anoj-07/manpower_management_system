from django.db import models
from apps.config.models.common_models import CommonBase


class ClientModel(CommonBase):
    """Clients records who are going for jobs"""

    name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=15)
    going_country = models.ForeignKey(
        "address_book.Country",
        on_delete=models.PROTECT,
        name="client",
        help_text="country name in which he/she going",
    )
    passport_number = models.CharField(max_length=20)
    nid_number = models.CharField(max_length=30)
    citizenship_number = models.CharField(max_length=30)
    address = models.CharField(max_length=200)
    profession_going = models.ForeignKey(
        "records.CompanyJob",
        on_delete=models.PROTECT,
        related_name="clients",
        help_text="In which profession(job) he/she going for",
    )
    depature_date = models.DateField()
    tenure_date = models.DateField(
        null=True, help_text="visa or working permit valid end date"
    )

    def __str__(self):
        return self.name

    class Meta:
        db_table = "client_records"
