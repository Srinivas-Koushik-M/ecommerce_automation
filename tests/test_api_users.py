import pytest
from api.users_api import UsersAPI
from utils.response_validator import ResponseValidator
from utils.schema_validator import SchemaValidator
from utils.allure_helper import AllureHelper


@pytest.mark.api
def test_get_users(api_headers):


    response = UsersAPI.get_users(headers=api_headers)
    AllureHelper.attach_request("https://dummyjson.com/users")
    AllureHelper.attach_response(response)

    ResponseValidator.validate_status_code(response, 200)
    ResponseValidator.validate_response_time(response, 2)

    data = response.json()
    print(data)
    first_user = data["users"][0]
    SchemaValidator.validate_schema(first_user,"schemas/user_schema.json")
    ResponseValidator.validate_key_present(first_user, 'id')
    ResponseValidator.validate_key_present(first_user, "name")
    ResponseValidator.validate_key_present(first_user, "email")

    print(response.elapsed.total_seconds())