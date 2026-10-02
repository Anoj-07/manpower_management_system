from django.utils.html import format_html
from django.utils import timezone

from django.urls import reverse
from unfold.decorators import display


class RowActionsMixin:
    """Adds view / edit / delete icon buttons as the last column of the list."""

    def get_list_display(self, request):
        return (*super().get_list_display(request), "row_actions")

    @display(description="Actions")
    def row_actions(self, obj):
        meta = self.model._meta

        def url(name):
            return reverse(
                f"admin:{meta.app_label}_{meta.model_name}_{name}", args=[obj.pk]
            )

        return format_html(
            '<div style="display:flex;align-items:center;gap:12px;">'
            '<a href="{}" title="View"><span class="material-symbols-outlined" style="font-size:20px;">visibility</span></a>'
            '<a href="{}" title="Edit"><span class="material-symbols-outlined" style="font-size:20px;">edit</span></a>'
            '<a href="{}" title="Delete" style="color:#dc2626;"><span class="material-symbols-outlined" style="font-size:20px;">delete</span></a>'
            "</div>",
            url("change"),
            url("change"),
            url("delete"),
        )


class AuditAdminMixin:
    """Fills created_by/at and updated_by/at automatically on save."""

    def save_model(self, request, obj, form, change):
        now = timezone.now()
        if not change:
            obj.created_by = request.user
            obj.created_at = now
        obj.updated_by = request.user
        obj.updated_at = now
        super().save_model(request, obj, form, change)
