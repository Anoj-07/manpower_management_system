from rest_framework.response import Response
from rest_framework import status


class ApiResponse:
    @staticmethod
    def success_response(
        message="Request successful",
        data=None,
        status_code=status.HTTP_200_OK,
    ):
        return Response(
            {
                "success": True,
                "message": message,
                "data": data,
            },
            status=status_code,
        )

    @staticmethod
    def error_response(
        message="Bad request",
        error=None,
        status_code=status.HTTP_400_BAD_REQUEST,
    ):
        return Response(
            {
                "success": False,
                "message": message,
                "error": error,
            },
            status=status_code,
        )

    @staticmethod
    def internal_server_error(
        error=None,
        message="Internal server error",
    ):
        return Response(
            {
                "success": False,
                "message": message,
                "error": str(error) if error else None,
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )
