from django.utils import timezone

class HomeService:

    @staticmethod
    def create_home(serializer):
        """
        Serializer already injects created_at / created_by in validate().
        We save here.
        """
        instance = serializer.save()
        return instance

    @staticmethod
    def update_home(serializer):
        """
        Serializer already injects updated_at / updated_by in validate().
        """
        return serializer.save()

    @staticmethod
    def soft_delete_home(instance, user):
        instance.is_delete = True
        instance.updated_at = timezone.now()
        instance.updated_by = user
        instance.save(update_fields=['is_delete', 'updated_at', 'updated_by'])
        return instance