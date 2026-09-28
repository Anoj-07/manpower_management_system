from apps.config.common.permission import BaseApiView
from apps.records.models import ClientModel
from apps.records.api.serializers.client_record_serializer import (
    ClientReadOnlySerializer,
    ClientSerializer,
)


class ClientCreateListApiview(BaseApiView):
    def get(self, request):
        try:
            qs = ClientModel.objects.filter(is_delete=False)
            serializer = ClientReadOnlySerializer(qs, many=True)
            return
        except Exception as exc:
            pass
