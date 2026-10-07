from website_contents.models import Home

class HomeSelector:

    @staticmethod
    def get_all_home():
        return Home.objects.filter(is_delete=False).order_by('-created_at')

    @staticmethod
    def get_active_home():
        return Home.objects.filter(is_delete=False, is_active=True)

    @staticmethod
    def get_home_by_reference_id(reference_id):
        return Home.objects.filter(reference_id=reference_id, is_delete=False).first()
