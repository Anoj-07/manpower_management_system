from django.contrib import admin
from unfold.admin import ModelAdmin
from apps.config.common.admin import RowActionsMixin
from apps.records.models import CompanyJob
from django.utils.translation import gettext_lazy as _


@admin.register(CompanyJob)
class CompanyJobAdmin(RowActionsMixin, ModelAdmin):
    list_display = ("job_title", "company__name", "salary", "vacancies")
    list_filter = ("company__name",)
    search_fields = ("job_title", "company__name")
    list_select_related = ("company",)
    list_per_page = 25
    list_filter_submit = True
    list_fullwidth = True

    fieldsets = (
        ("Job", {"fields": ("company", "job_title", "description")}),
        ("Offer", {"fields": ("salary", "vacancies")}),
    )

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        field = super().formfield_for_foreignkey(db_field, request, **kwargs)
        if db_field.name == "company":
            field.label_from_instance = lambda obj: obj.name
        return field
