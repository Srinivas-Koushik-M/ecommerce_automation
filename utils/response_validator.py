from utils.api_exceptions import APIRequestException

class ResponseValidator:


    @staticmethod
    def validate_status_code(response, expected):

        # assert response.status_code == expected, (
        #     f"Expected {expected}, "
        #     f"Actual {response.status_code}"
        # )
        if response.status_code != expected:
            raise APIRequestException(
            f"Expected {expected}, "
            f"Actual {response.status_code}"
            )

    @staticmethod
    def validate_key_present(data, key):

        assert key in data, (
            f"{key} not found in response"
        )

    @staticmethod
    def validate_response_time(response, max_time):
        assert response.elapsed.total_seconds() < max_time, (
            f"Response took "
            f"{response.elapsed.total_seconds()} sec"
        )