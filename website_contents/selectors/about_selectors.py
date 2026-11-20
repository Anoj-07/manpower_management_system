from website_contents.models.model_about import About


def get_active_abouts():
    return About.objects.filter(is_delete=False).order_by("order", "id")