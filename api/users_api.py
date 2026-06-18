from api.base_api import BaseAPI


class UsersAPI:

    @staticmethod
    def get_users(headers=None):
        return BaseAPI.get("users", headers=headers)
