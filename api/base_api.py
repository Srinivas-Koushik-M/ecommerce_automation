# import requests
from utils.session_manager import SessionManager
from utils.api_config_reader import APIConfigReader
from utils.retry_decorator import retry

from utils.api_logger import APILogger
logger = APILogger.get_logger()

class BaseAPI:

    # BASE_URL = "https://jsonplaceholder.typicode.com"
    BASE_URL = APIConfigReader.get_base_url()


    @staticmethod
    @retry(max_attempts=3, delay=2)
    def get(endpoint, headers=None, params = None):
        url = f"{BaseAPI.BASE_URL}/{endpoint}"
        logger.info(f"GET Request: {url}")

        # response = requests.get(url, headers=headers , timeout=10)
        session = SessionManager.get_session()
        response = session.get(url, headers=headers, params=params, timeout=10)

        logger.info(f"Response Status: {response.status_code}")

        return response

    @staticmethod
    @retry(max_attempts=3, delay=2)
    def post(endpoint, payload, headers = None):
        url = f"{BaseAPI.BASE_URL}/{endpoint}"
        logger.info(f"POST Request: {url}")

        # response = requests.post(url,json=payload, headers=headers, timeout=10)
        session = SessionManager.get_session()
        response = session.post(url, json=payload, headers=headers, timeout=10)

        logger.info(f"Response Status: {response.status_code}")
        return response

    @staticmethod
    @retry(max_attempts=3, delay=2)
    def put(endpoint, payload, headers = None):
        url = f"{BaseAPI.BASE_URL}/{endpoint}"
        logger.info(f"PUT Request: {url}")

        # response = requests.put(url,json=payload, headers=headers, timeout=10)
        session = SessionManager.get_session()
        response = session.put(url, json=payload, headers=headers, timeout=10)

        logger.info(f"Response Status: {response.status_code}")


        return response

    @staticmethod
    @retry(max_attempts=3, delay=2)
    def delete(endpoint, headers = None):
        url = f"{BaseAPI.BASE_URL}/{endpoint}"
        logger.info(f"Delete Request: {url}")

        # response = requests.delete(url, headers=headers, timeout=10)
        session = SessionManager.get_session()
        response = session.delete(url, headers=headers, timeout=10)

        logger.info(f"Response Status: {response.status_code}")


        return response


    @staticmethod
    def upload_files(endpoint, file_path, headers=None):
        url = f"{BaseAPI.BASE_URL}/{endpoint}"
        logger.info(f"file Upload Request: {url}")

        with open(file_path, "rb") as file:
            files = {"file": file}

        response = SessionManager.get_session().post(
            url,
            files=files,
            headers=headers,
            timeout=10)

        return response
