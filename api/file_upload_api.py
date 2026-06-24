from api.base_api import BaseAPI

class FileUploadAPI:

    @staticmethod
    def upload_file(file_path):
        url = "https://postman-echo.com/post"

        with open(file_path, "rb") as file:
            files = {"file": file}

            session = BaseAPI.get_session() if hasattr(BaseAPI, "get_session") else None

            import requests
            response = requests.post(
                url, files=files
            )

        return response