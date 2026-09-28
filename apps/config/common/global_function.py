import uuid
from apps.config.common.exception import CustomAPIException


def uuid_generate():
    return uuid.uuid4().hex


def model_validation(model_name, error_msg, filter_query):
    try:
        if not model_name.objects.filter(**filter_query).exists():
            raise CustomAPIException(error_msg)

        return model_name.objects.get(**filter_query)

    except CustomAPIException as exe:
        raise CustomAPIException(exe.detail)

    except Exception as exe:
        raise Exception(exe)
