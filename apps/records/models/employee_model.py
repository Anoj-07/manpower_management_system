from django.db import models
from django.core.validators import RegexValidator
from apps.config.models.common_models import CommonBase


class EmployeeRecords(CommonBase):
    """Employee Records that are availabe for apply"""
    phone_regex = RegexValidator(
            regex=r'^\d{10}$',
            message="Mobile number must be exactly 10 digits long."
        )
        
    name = models.CharField(max_length=50)
    address = models.CharField(max_length=100)
    salary = models.PositiveIntegerField()
    citizenship_number = models.CharField(
    max_length=30,
    validators=[
        RegexValidator(
            regex=r"^\d+$",
            message="Citizenship number must contain digits only.",
        )
    ],
    help_text="Numbers only, no special characters.",
)
    image = models.ImageField(upload_to="media/employee_records/", null=True, blank=True)
    mobile_number = models.CharField(
            validators=[phone_regex], 
            max_length=10, 
        )
    
    def __str__(self):
        return self.name

    class Meta:
        db_table = "employee_records"



