from rest_framework.views import APIView
from rest_framework import status
from apps.config.common.permission import BaseApiView
from apps.config.common.response import ApiResponse
from website_contents.api.serializers.home_serializer import (
    HomeWriteSerializer,
    HomeReadSerializer,
)
from website_contents.selectors.home_selectors import HomeSelector
from website_contents.services.home_service import HomeService


class websiteHomeListApiView(APIView):
    pass


class HomeListCreateAPIView(BaseApiView):
    """
    GET  -> list all Home records (active filter optional)
    POST -> create a new Home record
    """

    def get(self, request):
        try:
            is_active = request.query_params.get("is_active")

            queryset = HomeSelector.get_all_home()
            if is_active is not None:
                queryset = queryset.filter(
                    is_active=is_active.lower() in ("1", "true", "yes")
                )

            serializer = HomeReadSerializer(
                queryset, many=True, context={"request": request}
            )
            return ApiResponse.success_response(
                message="Home list fetched successfully",
                data=serializer.data,
            )
        except Exception as e:
            return ApiResponse.internal_server_error(error=e)

    def post(self, request):
        try:
            serializer = HomeWriteSerializer(
                data=request.data, context={"request": request}
            )
            if not serializer.is_valid():
                return ApiResponse.error_response(
                    message="Validation error",
                    error=serializer.errors,
                    status_code=status.HTTP_400_BAD_REQUEST,
                )

            instance = HomeService.create_home(serializer)
            read_serializer = HomeReadSerializer(instance, context={"request": request})
            return ApiResponse.success_response(
                message="Home created successfully",
                data=read_serializer.data,
                status_code=status.HTTP_201_CREATED,
            )
        except Exception as e:
            return ApiResponse.internal_server_error(error=e)


class HomeDetailAPIView(BaseApiView):
    """
    GET    -> retrieve one Home
    PUT    -> full update
    PATCH  -> partial update
    DELETE -> soft delete
    """

    def get_object(self, reference_id):
        return HomeSelector.get_home_by_reference_id(reference_id)

    def get(self, request, reference_id):
        try:
            instance = self.get_object(reference_id)
            if not instance:
                return ApiResponse.error_response(
                    message="Home not found",
                    status_code=status.HTTP_404_NOT_FOUND,
                )
            serializer = HomeReadSerializer(instance, context={"request": request})
            return ApiResponse.success_response(
                message="Home fetched successfully",
                data=serializer.data,
            )
        except Exception as e:
            return ApiResponse.internal_server_error(error=e)

    def put(self, request, reference_id):
        return self._update(request, reference_id, partial=True)

    def _update(self, request, reference_id, partial):
        try:
            instance = self.get_object(reference_id)
            if not instance:
                return ApiResponse.error_response(
                    message="Home not found",
                    status_code=status.HTTP_404_NOT_FOUND,
                )

            serializer = HomeWriteSerializer(
                instance,
                data=request.data,
                partial=partial,
                context={"request": request},
            )
            if not serializer.is_valid():
                return ApiResponse.error_response(
                    message="Validation error",
                    error=serializer.errors,
                    status_code=status.HTTP_400_BAD_REQUEST,
                )

            updated = HomeService.update_home(serializer)
            read_serializer = HomeReadSerializer(updated, context={"request": request})
            return ApiResponse.success_response(
                message="Home updated successfully",
                data=read_serializer.data,
            )
        except Exception as e:
            return ApiResponse.internal_server_error(error=e)

    def delete(self, request, reference_id):
        try:
            instance = self.get_object(reference_id)
            if not instance:
                return ApiResponse.error_response(
                    message="Home not found",
                    status_code=status.HTTP_404_NOT_FOUND,
                )

            HomeService.soft_delete_home(instance)
            return ApiResponse.success_response(
                message="Home deleted successfully",
                data=None,
            )
        except Exception as e:
            return ApiResponse.internal_server_error(error=e)
