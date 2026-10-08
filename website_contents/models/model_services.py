from django.db import models
from django.utils.text import slugify
from apps.config.models.common_models import CommonBase


class Service(CommonBase):
    title = models.CharField(max_length=200, null=False)
    short_description = models.CharField(max_length=300, null=False)
    description = models.TextField(null=False)
    icon = models.CharField(
        max_length=100, null=True, help_text="e.g. FontAwesome icon class"
    )
    image = models.ImageField(upload_to="media/services/", null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "website_service"
        ordering = ["order", "-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
