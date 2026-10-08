from django.db import models
from apps.config.models.common_models import CommonBase


class Home(CommonBase):
    title = models.CharField(max_length=200, null=False)
    subtitle = models.CharField(max_length=300, null=True)
    hero_image = models.ImageField(upload_to="media/home/", null=True, blank=True)
    description = models.TextField(null=True)
    cta_text = models.CharField(
        max_length=100, null=True, help_text="Call to action button text"
    )
    cta_link = models.URLField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "website_home"
        verbose_name = "Home"
        verbose_name_plural = "Home"

    def __str__(self):
        return self.title
