from django.db import models
from apps.config.models.common_models import CommonBase


class Contact(CommonBase):
    address = models.CharField(max_length=300, null=True)
    phone = models.CharField(max_length=50, null=True)
    email = models.EmailField(null=True)
    map_embed = models.TextField(null=True, help_text="Google Maps embed code")
    facebook = models.URLField(null=True, blank=True)
    twitter = models.URLField(null=True, blank=True)
    instagram = models.URLField(null=True, blank=True)
    linkedin = models.URLField(null=True, blank=True)

    class Meta:
        db_table = "website_contact"
        verbose_name = "Contact Info"
        verbose_name_plural = "Contact Info"

    def __str__(self):
        return self.email or "Contact Info"


class ContactMessage(CommonBase):
    name = models.CharField(max_length=150, null=False)
    email = models.EmailField(null=False)
    phone = models.CharField(max_length=50, null=True)
    subject = models.CharField(max_length=200, null=False)
    message = models.TextField(null=False)
    is_read = models.BooleanField(default=False)

    class Meta:
        db_table = "website_contact_message"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject}"
