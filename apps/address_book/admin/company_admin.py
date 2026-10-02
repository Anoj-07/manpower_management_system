from django.contrib import admin

from unfold.admin import ModelAdmin

from apps.address_book.models import Company
from apps.config.common.admin import AuditAdminMixin, RowActionsMixin


@admin.register(Company)
class CompanyAdmin(AuditAdminMixin, RowActionsMixin, ModelAdmin):
    # List page
    list_display = ("name", "address", "country__name")
    list_filter = ("country__name",)
    search_fields = ("name", "address", "country__name")
    list_select_related = ("country",)
    ordering = ("name",)
    list_per_page = 25
    list_filter_submit = True
    list_fullwidth = True

    # Create / update pages
    fieldsets = ((None, {"fields": ("name", "address", "country", "remarks")}),)
    compressed_fields = True
    warn_unsaved_form = True
    save_on_top = True

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        if db_field.name == "remarks":
            kwargs["required"] = False  # optional in the form
        return super().formfield_for_dbfield(db_field, request, **kwargs)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        field = super().formfield_for_foreignkey(db_field, request, **kwargs)
        if db_field.name == "country":
            field.label_from_instance = lambda obj: obj.name
        return field
