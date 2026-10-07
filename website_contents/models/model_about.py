from django.db import models
from apps.config.models.common_models import CommonBase


class About(CommonBase):
    title = models.CharField(max_length=200, null=False)
    subtitle = models.CharField(max_length=300, null=True)
    content = models.TextField(null=False)
    image = models.ImageField(upload_to='media/about/', null=True, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = 'website_about'
        verbose_name = "About"
        verbose_name_plural = "About"

    def __str__(self):
        return self.title


