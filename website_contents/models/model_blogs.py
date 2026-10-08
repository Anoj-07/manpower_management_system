from django.db import models
from django.utils.text import slugify
from apps.config.common import global_function
from apps.config.models.common_models import CommonBase


class Blog(CommonBase):
    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("published", "Published"),
    ]

    title = models.CharField(max_length=250, null=False)
    author = models.CharField(max_length=150, null=False)
    category = models.CharField(max_length=100, null=True)
    tags = models.CharField(max_length=300, null=True, help_text="Comma separated tags")
    featured_image = models.ImageField(upload_to="media/blogs/", null=True, blank=True)
    excerpt = models.CharField(max_length=400, null=True)
    content = models.TextField(null=False)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="draft")
    views = models.PositiveIntegerField(default=0)
    published_at = models.DateTimeField(null=True, blank=True)
    link = models.URLField(null=True)

    class Meta:
        db_table = "website_blog"
        ordering = ["-published_at", "-created_at"]

    def __str__(self):
        return self.title
