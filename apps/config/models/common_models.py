from django.db import models
from apps.config.common import global_function

# Create your models here.


class CommonBase(models.Model):
    reference_id = models.UUIDField(
        unique=True, null=False, default=global_function.uuid_generate
    )
    created_at = models.DateTimeField(null=True)
    created_by = models.ForeignKey(
        "authx.User",
        on_delete=models.PROTECT,
        db_column="created_by",
        related_name="+",
    )
    updated_at = models.DateTimeField(null=True)
    updated_by = models.ForeignKey(
        "authx.User",
        on_delete=models.PROTECT,
        null=True,
        db_column="updated_by",
        related_name="+",
    )
    is_delete = models.BooleanField(default=False)
    remarks = models.CharField(max_length=300, null=True)
    remarks1 = models.CharField(max_length=300, null=True)

    class Meta:
        abstract = True
