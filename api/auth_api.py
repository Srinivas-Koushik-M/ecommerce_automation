from api.base_api import BaseAPI

class AuthAPI:

    @staticmethod
    def login(username, password):

        payload = {
            'username': username,
            'password': password
        }

        return BaseAPI.post(
            "auth/login",
            payload
        )