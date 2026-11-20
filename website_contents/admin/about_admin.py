from django.contrib import admin
from django.utils import timezone
from django.utils.html import format_html
from unfold.admin import ModelAdmin as UnfoldModelAdmin

from website_contents.models.model_about import About


@admin.register(About)
class AboutAdmin(UnfoldModelAdmin):
    list_display = ("title", "subtitle", "image_preview", "order", "updated_at")
    list_editable = ("order",)
    list_display_links = ("title",)
    search_fields = ("title", "subtitle", "content")
    ordering = ("order", "id")
    readonly_fields = ("reference_id", "image_preview", "created_at", "created_by",
                       "updated_at", "updated_by")

    fieldsets = (
        (None, {"fields": ("title", "subtitle", "content", "image", "image_preview", "order")}),
        ("Audit", {
            "classes": ("collapse",),
            "fields": ("reference_id", "created_at", "created_by", "updated_at", "updated_by"),
        }),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).filter(is_delete=False)

    def save_model(self, request, obj, form, change):
        now = timezone.now()
        if change:
            obj.updated_at = now
            obj.updated_by = request.user
        else:
            obj.created_at = now
            obj.created_by = request.user
        super().save_model(request, obj, form, change)

    def delete_model(self, request, obj):
        obj.is_delete = True
        obj.updated_at = timezone.now()
        obj.updated_by = request.user
        obj.save(update_fields=["is_delete", "updated_at", "updated_by"])

    def delete_queryset(self, request, queryset):
        queryset.update(is_delete=True, updated_at=timezone.now(), updated_by=request.user)

    @admin.display(description="Image")
    def image_preview(self, obj):
        if obj and obj.image:
            return format_html(
                '<img src="{}" style="height:48px;border-radius:6px;object-fit:cover;" />',
                obj.image.url,
            )
        return "-"