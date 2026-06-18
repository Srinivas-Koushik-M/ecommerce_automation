from api.auth_api import AuthAPI
from utils.token_manager import TokenManager
from utils.response_validator import ResponseValidator

def test_auth():

    response = AuthAPI.login("emilys","emilyspass")

    ResponseValidator.validate_status_code(response, 200)
    ResponseValidator.validate_response_time(response, 2)

    data = response.json()
    # print(data)
    token = data["accessToken"]
    TokenManager.set_token(token)

    print(token)

    assert token is not None


