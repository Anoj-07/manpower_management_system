from django.db import models
from apps.config.models.common_models import CommonBase


class CompanyJob(CommonBase):
    """Jobs that are availabe for apply"""

    company = models.ForeignKey(
        "address_book.Company", on_delete=models.CASCADE, related_name="jobs"
    )
    job_title = models.CharField(max_length=255)
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    vacancies = models.PositiveIntegerField(default=1)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.job_title

    class Meta:
        db_table = "company_jobs"
