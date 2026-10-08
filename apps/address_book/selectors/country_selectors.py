from apps.address_book.models.model_country import Country


class CountrySelector:
    @staticmethod
    def get_country():
        return Country.objects.filter(is_delete=False).order_by("name")
