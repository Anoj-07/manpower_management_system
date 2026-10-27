from django.contrib import admin
from unfold.admin import ModelAdmin

from apps.config.common.admin import AuditAdminMixin, RowActionsMixin
from apps.records.models import EmployeeRecords


@admin.register(EmployeeRecords)
class EmployeeRecordsAdmin(AuditAdminMixin, RowActionsMixin, ModelAdmin):
    # -------------------------
    # List page
    # -------------------------
    list_display = (
        "name",
        "mobile_number",
        "address",
        "salary",
        "citizenship_number",
    )

    search_fields = (
        "name",
        "mobile_number",
        "address",
        "citizenship_number",
    )

    list_per_page = 25
    list_filter_submit = True
    list_fullwidth = True

    # -------------------------
    # Create / Update: 2 fields per row
    # -------------------------
    fieldsets = (
        (
            "Personal Information",
            {
                "fields": (
                    ("name", "mobile_number"),
                    ("address", "citizenship_number"),
                ),
            },
        ),
        (
            "Employment Details",
            {
                "fields": (
                    ("salary",),
                    ("image",),
                ),
            },
        ),
    )

    warn_unsaved_form = True
    save_on_top = True
