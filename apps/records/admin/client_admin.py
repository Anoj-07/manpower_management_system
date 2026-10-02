from django.contrib import admin
from unfold.admin import ModelAdmin

from apps.config.common.admin import AuditAdminMixin, RowActionsMixin
from apps.records.models import ClientModel


@admin.register(ClientModel)
class ClientModelAdmin(AuditAdminMixin, RowActionsMixin, ModelAdmin):

    # -------------------------
    # List page
    # -------------------------
    list_display = (
        "name",
        "phone_number",
        "client_name",
        "profession_name",
        "depature_date",
        "tenure_date",
    )

    list_filter = (
        "client__name",
        "profession_going__job_title",
        "depature_date",
    )

    search_fields = (
        "name",
        "phone_number",
        "passport_number",
        "nid_number",
        "citizenship_number",
    )

    list_select_related = (
        "client",
        "profession_going",
    )

    list_per_page = 25
    list_filter_submit = True
    list_fullwidth = True

    # -------------------------
    # Create / Update: 2 fields per row
    # -------------------------
    fieldsets = (
        (
            "Personal & documents",
            {
                "fields": (
                    ("name", "phone_number"),
                    ("address", "citizenship_number"),
                    ("passport_number", "nid_number"),
                ),
            },
        ),
        (
            "Job & travel",
            {
                "fields": (
                    ("client", "profession_going"),
                    ("depature_date", "tenure_date"),
                ),
            },
        ),
    )

    warn_unsaved_form = True
    save_on_top = True

    # -------------------------
    # ForeignKey labels
    # -------------------------
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        field = super().formfield_for_foreignkey(db_field, request, **kwargs)

        if db_field.name == "client":
            field.label_from_instance = lambda obj: obj.name

        elif db_field.name == "profession_going":
            field.label_from_instance = lambda obj: obj.job_title

        return field

    # -------------------------
    # List display helpers
    # -------------------------
    @admin.display(description="Country", ordering="client__name")
    def client_name(self, obj):
        return obj.client.name if obj.client else "-"

    @admin.display(description="Profession", ordering="profession_going__job_title")
    def profession_name(self, obj):
        return obj.profession_going.job_title if obj.profession_going else "-"