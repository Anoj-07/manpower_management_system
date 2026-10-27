from rest_framework import status
from apps.config.common.permission import BaseApiView
from apps.config.common.response import ApiResponse
from apps.config.common.pagination import paginate_response

from website_contents.selectors.about_selectors import AboutSelector
from website_contents.services.about_service import AboutService

from website_contents.api.serializers.about_serializer import (
    AboutWriteSerializer,
    AboutReadSerializer,
)


class AboutListCreateApiView(BaseApiView):
    def get(self, request):
        try:
            search = request.query_params.get("search")
            qs = AboutSelector.get_about()

            if search:
                qs = qs.filter(title__icontains=search)

            return paginate_response(
                request,
                qs,
                AboutReadSerializer,
            )

        except Exception as exc:
            return ApiResponse.internal_server_error(error=exc)

    def post(self, request):
        try:
            serializer = AboutWriteSerializer(data=request.data)
            if serializer.is_valid():
                instance = AboutService.create_about(serializer)

                read_serializer = AboutReadSerializer(
                    instance, context={"request": request}
                )
                return ApiResponse.success_response(
                    data=read_serializer.data,
                    message="About Section Created SucessFully.",
                )

            return ApiResponse.error_response(serializer.errors)

        except Exception as e:
            return ApiResponse.internal_server_error(error=e)


class AboutDetailApiView(BaseApiView):
    def get(self, request, ref_id):
        try:
            qs = AboutSelector.get_about_ref_id(ref_id)
            serializer = AboutReadSerializer(qs, context={"request": request})
            return ApiResponse.success_response(
                data=serializer.data,
            )

        except Exception as exc:
            return ApiResponse.internal_server_error(error=exc)

    def put(self, request, ref_id):
        try:
            qs = AboutSelector.get_about_ref_id(ref_id)
            serializer = AboutWriteSerializer(
                qs, data=request.data, partial=True, context={"request": request}
            )
            if serializer.is_valid():
                instance = AboutService.update_about(serializer)
                read_serializer = AboutReadSerializer(
                    instance, context={"request": request}
                )
                return ApiResponse.success_response(
                    data=read_serializer.data,
                    message="About Section Update Successfull",
                )

            return ApiResponse.error_response(error=serializer.errors)

        except Exception as exc:
            return ApiResponse.internal_server_error(error=exc)

    def delete(self, request, ref_id):
        try:
            qs = AboutSelector.get_about_ref_id(ref_id)
            AboutService.soft_delete_about(qs)

            return ApiResponse.success_response(message="About delete sucessfully")

        except Exception as e:
            return ApiResponse.internal_server_error(error=e)
