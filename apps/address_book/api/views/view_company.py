from apps.config.common.permission import BaseApiView
from apps.config.common.response import ApiResponse
from apps.address_book.models import Company
from apps.address_book.api.serializers.serializer_company import (
    CompanyReadOnlySerializer,
    CompanySerializer,
)

import pyinstrument

class CompanyApiView(BaseApiView):
    def get(self, request):
        try:
            qs = Company.objects.select_related('country').filter(is_delete=False)
            serializer = CompanyReadOnlySerializer(qs, many=True)
            return ApiResponse.success_response(
                data=serializer.data,
            )

        except Exception as exc:
            return ApiResponse.internal_server_error(
                error=str(exc), message="interal Server Error"
            )

    def post(self, request):
        try:
            serializer = CompanySerializer(data=request.data)
            if serializer.is_valid():
                instance = serializer.save()
                data = CompanyReadOnlySerializer(instance)
                return ApiResponse.success_response(
                    data=data.data,
                    message="Company Created SucessFully",
                    status_code=201,
                )

            return ApiResponse.error_response(error=serializer.errors)

        except Exception as exc:
            return ApiResponse.internal_server_error(error=str(exc))


class CompanyDetailApiView(BaseApiView):
    def get(self, request, pk):
        try:
            qs = Company.objects.filter(is_delete=False, reference_id=pk).first()
            serializer = CompanyReadOnlySerializer(qs)
            return ApiResponse.success_response(data=serializer.data)

        except Exception as exc:
            return ApiResponse.internal_server_error(error=str(exc))

    def put(self, request, pk):
        try:
            qs = Company.objects.filter(is_delete=False, reference_id=pk).first()
            serializer = CompanySerializer(
                qs,
                data=request.data,
                partial=True,
                context={"request": request},
            )
            if serializer.is_valid():
                instance = serializer.save()
                data = CompanyReadOnlySerializer(instance)
                return ApiResponse.success_response(
                    data=data.data, message="Company Updated Sucessfully"
                )

            return ApiResponse.error_response(error=serializer.errors)

        except Exception as exc:
            return ApiResponse.internal_server_error(error=str(exc))

    def delete(self, request, pk):
        try:
            qs = Company.objects.filter(is_delete=False, reference_id=pk).first()
            qs.is_delete = True
            qs.save()
            return ApiResponse.success_response(message="Company deleted Sucessfully")

        except Exception as exc:
            return ApiResponse.internal_server_error(error=str(exc))
