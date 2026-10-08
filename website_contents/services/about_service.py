from django.utils import timezone


class AboutService:
    @staticmethod
    def create_about(serializer):
        """
        Serializer already injects created_at / created_by in validate().
        We save here.
        """
        instance = serializer.save()
        return instance

    @staticmethod
    def update_about(serializer):
        """
        Serializer already injects updated_at / updated_by in validate().
        """
        instance = serializer.save()
        return instance

    @staticmethod
    def soft_delete_about(instance):
        instance.is_delete = True
        instance.save(
            update_fields=[
                "is_delete",
            ]
        )
        return instance
