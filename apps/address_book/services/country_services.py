from apps.address_book.models.model_country import Country

class CountryService:

    @staticmethod
    def create_country(serializer):
        """
        Serializer already injects created_at / created_by in validate().
        We save here.
        """
        if serializer.is_valid():
            instance = serializer.save()
            
        return instance
    