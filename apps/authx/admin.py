from django.contrib import admin
from django.contrib.auth.admin import GroupAdmin as BaseGroupAdmin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group, Permission
from django.db.models import Count

from unfold.admin import ModelAdmin
from unfold.decorators import display
from unfold.forms import AdminPasswordChangeForm, UserChangeForm, UserCreationForm

from apps.authx.models import User

# Replace Django's default Group admin with the Unfold-styled one
admin.site.unregister(Group)


@admin.register(Permission)
class PermissionAdmin(ModelAdmin):
    """Needed so Group.permissions can use the autocomplete dropdown."""

    search_fields = ("name", "codename", "content_type__app_label")
    list_display = ("name", "codename", "content_type")
    list_select_related = ("content_type",)


@admin.register(User)
class UserAdmin(BaseUserAdmin, ModelAdmin):
    form = UserChangeForm
    add_form = UserCreationForm
    change_password_form = AdminPasswordChangeForm

    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "display_status",
        "is_staff",
        "display_groups",
        "date_joined",
    )
    list_filter = ("is_active", "is_staff", "is_superuser", "groups", "date_joined")
    search_fields = ("username", "email", "first_name", "last_name")
    ordering = ("-date_joined",)
    list_per_page = 25
    list_filter_submit = True
    list_fullwidth = True
    autocomplete_fields = ("groups",)

    fieldsets = (
        (None, {"fields": ("username", "password")}),
        ("Personal info", {"fields": ("first_name", "last_name", "email")}),
        (
            "Access",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                ),
            },
        ),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )

    def get_queryset(self, request):
        return super().get_queryset(request).prefetch_related("groups")

    @display(
        description="Status",
        label={True: "success", False: "danger"},
    )
    def display_status(self, obj):
        return obj.is_active

    @display(description="Groups", label=True)
    def display_groups(self, obj):
        return [group.name for group in obj.groups.all()]


@admin.register(Group)
class GroupAdmin(BaseGroupAdmin, ModelAdmin):
    list_display = ("name", "permission_count")
    search_fields = ("name",)
    autocomplete_fields = ("permissions",)

    def get_queryset(self, request):
        return (
            super()
            .get_queryset(request)
            .annotate(_permission_count=Count("permissions"))
        )

    @display(description="Permissions", ordering="_permission_count")
    def permission_count(self, obj):
        return obj._permission_count
