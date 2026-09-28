from apps.address_book.models import Company
from apps.config.common.exception import CustomAPIException


def validate_company_unique(name, country, instance=None):
    """
    Validate that an active company with the same
    name + country does not already exist.

    instance:
        Existing Company object when updating.
        None when creating.
    """

    queryset = Company.objects.filter(
        name__iexact=name,
        country=country,
        is_delete=False,
    )

    # During UPDATE, exclude the current company
    if instance:
        queryset = queryset.exclude(
            pk=instance.pk
        )

    if queryset.exists():
        raise CustomAPIException(
            "Company with this name already exists in this country."
        )

    return True