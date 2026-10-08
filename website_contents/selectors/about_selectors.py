from website_contents.models.model_about import About


class AboutSelector:
    @staticmethod
    def get_about():
        return About.objects.filter(is_delete=False).order_by("order")

    @staticmethod
    def get_about_ref_id(ref_id):
        return About.objects.get(reference_id=ref_id, is_delete=False)
