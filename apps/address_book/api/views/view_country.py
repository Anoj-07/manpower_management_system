from apps.config.common.permission import BaseApiView
from apps.config.common.response import ApiResponse
from apps.config.common.pagination import paginate_response
from apps.address_book.selectors import country_selectors
from apps.address_book.api.serializers.serializer_country import CountrySerializer


class CountryListApiView(BaseApiView):
    def get(self, request):
        try:
            search = request.query_params.get("search")

            qs = country_selectors.CountrySelector.get_country()
            if search:
                qs = qs.filter(name__icontains=search)
            return paginate_response(
                request=request, queryset=qs, serializer_class=CountrySerializer
            )

        except Exception as exc:
            return ApiResponse.internal_server_error(error=exc)
