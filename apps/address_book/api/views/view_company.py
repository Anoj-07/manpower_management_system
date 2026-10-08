from apps.config.common.permission import BaseApiView
from apps.config.common.response import ApiResponse
from apps.address_book.models import Company
from apps.address_book.api.serializers.serializer_company import (
    CompanyReadOnlySerializer,
    CompanySerializer,
)
from apps.config.common.pagination import paginate_response
from apps.records.models.company_jobs_model import CompanyJob
from apps.config.common.exception import CustomAPIException


class CompanyApiView(BaseApiView):
    def get(self, request):
        try:
            search = request.query_params.get("search")
            qs = (
                Company.objects.select_related("country")
                .filter(is_delete=False)
                .order_by("-created_at")
            )

            if search:
                qs = qs.filter(name__icontains=search)

            return paginate_response(
                request=request, queryset=qs, serializer_class=CompanyReadOnlySerializer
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
                    data=data.data, message="Company Updated Successfully"
                )

            return ApiResponse.error_response(error=serializer.errors)

        except Exception as exc:
            return ApiResponse.internal_server_error(error=str(exc))

    def delete(self, request, pk):
        try:
            qs = Company.objects.filter(is_delete=False, reference_id=pk).first()
            company_job = CompanyJob.objects.filter(company=qs, is_delete=False)
            if company_job:
                raise CustomAPIException(
                    "This company Used in Company Job! Cannot be delete"
                )

            qs.is_delete = True
            qs.save()
            return ApiResponse.success_response(message="Company deleted Successfully")

        except CustomAPIException as exc:
            return ApiResponse.error_response(
                message="This company Used in Company Job! Cannot be delete"
            )

        except Exception as exc:
            return ApiResponse.internal_server_error(error=str(exc))
