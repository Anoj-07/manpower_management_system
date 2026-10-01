from apps.authx.models import User

user = User.objects.filter(is_superuser=True).first()
