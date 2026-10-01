from decimal import Decimal

from django.conf import settings
from django.db.models import Sum
from rest_framework.pagination import LimitOffsetPagination
from rest_framework.response import Response

MAX_PAGE_SIZE = getattr(settings, "MAX_PAGE_SIZE", 100)


class CustomLimitOffsetPagination(LimitOffsetPagination):
    default_limit = settings.PAGE_SIZE
    max_limit = 100
    limit_query_param = "limit"
    offset_query_param = "offset"


def global_pagiantion(request, queryset, serializer_class):
    params = request.query_params.copy()

    if "offset" not in params and "page" in params:
        page = int(params.get("page", 1))
        limit = int(params.get("limit", settings.PAGE_SIZE))
        params["offset"] = (page - 1) * limit
        params["limit"] = limit

        request._request.GET = params
    paginator = CustomLimitOffsetPagination()
    page_qs = paginator.paginate_queryset(queryset, request)

    if page_qs is not None:
        serializer = serializer_class(page_qs, many=True, context={"request": request})
        return paginator.get_paginated_response(serializer.data)

    return None


def global_pagiantion_custom_function(request, queryset, handler, many=True):
    params = request.query_params.copy()

    if "offset" not in params and "page" in params:
        try:
            page = int(params.get("page", 1))
            limit = int(params.get("limit", settings.PAGE_SIZE))
        except ValueError:
            page = 1
            limit = settings.PAGE_SIZE

        params["limit"] = limit
        params["offset"] = max((page - 1) * limit, 0)

        request._request.GET = params

    paginator = CustomLimitOffsetPagination()
    page_qs = paginator.paginate_queryset(queryset, request)

    if page_qs is not None:
        data = handler(request, page_qs)
        return paginator.get_paginated_response(data)

    return None


def _safe_int(value, default, minimum=1, maximum=None):
    try:
        result = int(value)
    except (TypeError, ValueError):
        return default
    if result < minimum:
        return minimum
    if maximum is not None and result > maximum:
        return maximum
    return result


def paginate_response(
    request,
    queryset,
    serializer_class,
    total_fields=None,
    context=None,
):

    default_page_size = getattr(settings, "PAGE_SIZE", 25) or 25
    raw_page_size = (
        request.query_params.get("page_size")
        or request.query_params.get("limit")
        or default_page_size
    )

    page_size = _safe_int(
        raw_page_size,
        default=default_page_size,
        minimum=1,
        maximum=MAX_PAGE_SIZE,
    )
    page = _safe_int(request.query_params.get("page", 1), default=1, minimum=1)

    total_records = queryset.count()
    total_pages = (total_records + page_size - 1) // page_size if total_records else 0

    if total_pages and page > total_pages:
        page = total_pages

    offset = (page - 1) * page_size
    page_qs = queryset[offset : offset + page_size]

    serializer_context = {"request": request}
    if context:
        serializer_context.update(context)
    serializer = serializer_class(page_qs, many=True, context=serializer_context)

    totals = {}
    if total_fields:
        aggregates = queryset.aggregate(**{field: Sum(field) for field in total_fields})
        for field, value in aggregates.items():
            if value is None:
                totals[field] = 0
            elif isinstance(value, Decimal):
                totals[field] = str(value)
            else:
                totals[field] = value

    return Response(
        {
            "success": True,
            "meta_data": {
                "total_records": total_records,
                "total_pages": total_pages,
                "current_page": page if total_records else 0,
                "page_size": page_size,
                "has_next": offset + page_size < total_records,
                "has_previous": page > 1 and total_records > 0,
                "totals": totals,
            },
            "data": serializer.data,
        }
    )


from decimal import Decimal
from django.conf import settings
from rest_framework.response import Response

MAX_PAGE_SIZE = getattr(settings, "MAX_PAGE_SIZE", 100)


def _safe_int(value, default, minimum=1, maximum=None):
    try:
        result = int(value)
    except (TypeError, ValueError):
        return default
    if result < minimum:
        return minimum
    if maximum is not None and result > maximum:
        return maximum
    return result


def paginate_list_response(request, data, total_fields=None):
    """
    Paginates a plain list of dicts (not a queryset) and returns the same
    response shape as paginate_response, including summed totals across
    the FULL list (not just the current page). THis is for non_serilizer data
    """
    default_page_size = getattr(settings, "PAGE_SIZE", 25) or 25
    raw_page_size = (
        request.query_params.get("page_size")
        or request.query_params.get("limit")
        or default_page_size
    )

    page_size = _safe_int(
        raw_page_size, default=default_page_size, minimum=1, maximum=MAX_PAGE_SIZE
    )
    page = _safe_int(request.query_params.get("page", 1), default=1, minimum=1)

    total_records = len(data)
    total_pages = (total_records + page_size - 1) // page_size if total_records else 0

    if total_pages and page > total_pages:
        page = total_pages

    offset = (page - 1) * page_size
    page_data = data[offset : offset + page_size]

    totals = {}
    if total_fields:
        for field in total_fields:
            value = sum((row.get(field) or 0) for row in data)
            totals[field] = str(value) if isinstance(value, Decimal) else value

    return Response(
        {
            "success": True,
            "meta_data": {
                "total_records": total_records,
                "total_pages": total_pages,
                "current_page": page if total_records else 0,
                "page_size": page_size,
                "has_next": offset + page_size < total_records,
                "has_previous": page > 1 and total_records > 0,
                "totals": totals,
            },
            "data": page_data,
        }
    )
