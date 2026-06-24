from api.file_upload_api import FileUploadAPI
from utils.response_validator import ResponseValidator


def test_file_upload():

    response = FileUploadAPI.upload_file(
        "test_data/sample.txt"
    )

    ResponseValidator.validate_status_code(
        response,
        200
    )

    data = response.json()

    assert "files" in data

    print(data["files"])