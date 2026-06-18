from api.base_api import BaseAPI

def test_retry():

    response = BaseAPI.get("invalid_endpoint")
    print(response.status_code)