from decimal import Decimal
from django.db.models import Q
from django.db.models import Avg, Max, Min
from apps.config.common.permission import BaseApiView
from apps.config.common.response import ApiResponse
from apps.config.common.pagination import paginate_response
from apps.records.api.serializers.company_job_serializer import (
    CompanyJobSerializer,
    CompanyJobReadOnlySerializer,
)
from apps.records.models.company_jobs_model import CompanyJob


class CompanyJobApiView(BaseApiView):
    def get(self, request):
        try:
            search = request.query_params.get("search")

            qs = (
                CompanyJob.objects.select_related("company", "company__country")
                .filter(is_delete=False)
                .order_by("-created_at")
            )
            if search:
                qs = qs.filter(
                    Q(job_title__icontains=search)
                    | Q(company__country__name__icontains=search)
                    | Q(company__name__icontains=search)
                )

            stats = qs.aggregate(
                average_salary=Avg("salary"),
                highest_salary=Max("salary"),
                lowest_salary=Min("salary"),
                highest_vacancies=Max("vacancies"),
                lowest_vacancies=Min("vacancies"),
            )

            response = paginate_response(
                request=request,
                queryset=qs,
                serializer_class=CompanyJobReadOnlySerializer,
                total_fields=["vacancies"],
            )
            response.data["meta_data"]["stats"] = {
                k: str(v) if isinstance(v, Decimal) else (v or 0)
                for k, v in stats.items()
            }
            return response

        except Exception as exc:
            return ApiResponse.internal_server_error(str(exc))

    def post(self, request):
        try:
            serializer = CompanyJobSerializer(
                data=request.data,
            )
            if serializer.is_valid():
                instance = serializer.save()
                resp_data = CompanyJobReadOnlySerializer(instance)
                return ApiResponse.success_response(
                    data=resp_data.data, message="Job created sucessfully"
                )

            return ApiResponse.error_response(error=serializer.errors)

        except Exception as exc:
            return ApiResponse.internal_server_error(str(exc))


from django.db.models import Avg, Max, Min


class CompanyJobDetailApiView(BaseApiView):
    def get(self, request, pk):
        try:
            qs = CompanyJob.objects.select_related("company", "company__country").get(
                is_delete=False, reference_id=pk
            )
            serializer = CompanyJobReadOnlySerializer(qs)
            return ApiResponse.success_response(
                data=serializer.data,
            )

        except Exception as exc:
            return ApiResponse.internal_server_error(str(exc))

    def put(self, request, pk):
        try:
            qs = CompanyJob.objects.select_related("company", "company__country").get(
                is_delete=False, reference_id=pk
            )
            serializer = CompanyJobSerializer(
                qs, data=request.data, context={"request": request}, partial=True
            )
            if serializer.is_valid():
                instance = serializer.save()
                resp_data = CompanyJobReadOnlySerializer(instance)
                return ApiResponse.success_response(
                    data=resp_data.data, message="Job Update Sucessfully"
                )

            return ApiResponse.error_response(error=serializer.errors)

        except Exception as exc:
            return ApiResponse.internal_server_error(error=str(exc))

    def delete(self, request, pk):
        try:
            qs = CompanyJob.objects.get(is_delete=False, reference_id=pk)
            qs.is_delete = True
            qs.save(update_fields=["is_delete"])
            return ApiResponse.success_response(message="Job Delete sucessfully")

        except Exception as exc:
            return ApiResponse.internal_server_error(error=str(exc))
