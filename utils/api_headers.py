from utils.token_manager import TokenManager

class APIHeaders:

    @staticmethod
    def default_headers():
        return {"Content-Type": "application/json"}

    @staticmethod
    def auth_headers():
        token = TokenManager.get_token()
        return {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}"
        }