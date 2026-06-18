from api.users_api import UsersAPI
from utils.response_validator import ResponseValidator


def test_custom_exception():

    response = UsersAPI.get_users()

    ResponseValidator.validate_status_code(
        response,
        201
    )