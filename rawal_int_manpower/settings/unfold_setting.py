from rawal_int_manpower.settings.base_settings import *
from django.templatetags.static import static

from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _


def superuser_only(request):
    return request.user.is_active and request.user.is_superuser


UNFOLD = {
    # Branding
    "SITE_TITLE": "Admin",
    "SITE_HEADER": "Rawal International Manpower",
    "SITE_SUBHEADER": "Management console",
    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": False,
    "BORDER_RADIUS": "8px",
    "DASHBOARD_CALLBACK": "apps.config.dashboard.dashboard_callback",
    # Colors: one primary + neutral base
    "STYLES": [
        lambda request: static("css/admin.css"),
    ],
    "COLORS": {
        "base": {
            "50": "oklch(98.4% .003 247.858)",
            "100": "oklch(96.8% .007 247.896)",
            "200": "oklch(92.9% .013 255.508)",
            "300": "oklch(86.9% .022 252.894)",
            "400": "oklch(70.4% .04 256.788)",
            "500": "oklch(55.4% .046 257.417)",
            "600": "oklch(44.6% .043 257.281)",
            "700": "oklch(37.2% .044 257.287)",
            "800": "oklch(27.9% .041 260.031)",
            "900": "oklch(20.8% .042 265.755)",
            "950": "oklch(12.9% .042 264.695)",
        },
        "primary": {
            "50": "oklch(96.2% .018 272.314)",
            "100": "oklch(93% .034 272.788)",
            "200": "oklch(87% .065 274.039)",
            "300": "oklch(78.5% .115 274.713)",
            "400": "oklch(67.3% .182 276.935)",
            "500": "oklch(58.5% .233 277.117)",
            "600": "oklch(51.1% .262 276.966)",
            "700": "oklch(45.7% .24 277.023)",
            "800": "oklch(39.8% .195 277.366)",
            "900": "oklch(35.9% .144 278.697)",
            "950": "oklch(25.7% .09 281.288)",
        },
        "font": {
            "subtle-light": "var(--color-base-500)",
            "subtle-dark": "var(--color-base-400)",
            "default-light": "var(--color-base-700)",
            "default-dark": "var(--color-base-300)",
            "important-light": "var(--color-base-900)",
            "important-dark": "var(--color-base-100)",
        },
    },
    # Sidebar
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": False,
        "navigation": [
            {
                "title": _("Dashboard"),
                "separator": False,
                "items": [
                    {
                        "title": _("Dashboard"),
                        "icon": "dashboard",
                        "link": reverse_lazy("admin:index"),
                    },
                ],
            },
            {
                "title": _("Access Control"),
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": _("Groups"),
                        "icon": "shield_person",
                        "link": reverse_lazy("admin:auth_group_changelist"),
                        "permission": superuser_only,
                    },
                    {
                        "title": _("Users"),
                        "icon": "person",
                        "link": reverse_lazy("admin:authx_user_changelist"),
                        "permission": superuser_only,
                    },
                ],
            },
            {
                "title": _("Master"),
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": _("Company"),
                        "icon": "business",
                        "link": reverse_lazy("admin:address_book_company_changelist"),
                    },
                ],
            },
            {
                "title": _("Records"),
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": _("Company Records"),
                        "icon": "work",
                        "link": reverse_lazy("admin:records_companyjob_changelist"),
                    },
                    {
                        "title": _("Client Records"),
                        "icon": "groups",
                        "link": reverse_lazy("admin:records_clientmodel_changelist"),
                    },
                    {
                        "title": _("Employee Records"),
                        "icon": "badge",
                        "link": reverse_lazy("admin:records_employeerecords_changelist"),
                    },
                ],
            },
            {
                "title": _("Reports"),
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": _("Reports"),
                        "icon": "analytics",
                        "link": "#",  # TODO: replace with your report page URL
                    },
                ],
            },
            {
                "title": _("Website Content"),
                "separator": True,
                "collapsible": True,
                "items": [
                    {
                        "title": _("Home Section"),
                        "icon": "home",
                        "link": '#',
                    },
                    {
                        "title": _("About Section"),
                        "icon": "info",
                        "link": reverse_lazy("admin:website_contents_about_changelist"),
                    },
                    {
                        "title": _("Service Section"),
                        "icon": "design_services",
                        "link": '#',
                    },
                    {
                        "title": _("Blogs"),
                        "icon": "article",
                        "link": '#',
                    },
                    {
                        "title": _("Contact"),
                        "icon": "contact_mail",
                        "link": '#',
                    },
                ],
            },
        ],
    },
}
