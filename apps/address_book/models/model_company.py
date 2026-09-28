from django.db import models
from apps.config.models.common_models import CommonBase


class Company(CommonBase):
    """Company those are Provides of jobs"""
    name = models.CharField(max_length=255)
    address = models.CharField(max_length=255)
    country = models.CharField(max_length=100)

    class Meta:
        db_table = "companies"
