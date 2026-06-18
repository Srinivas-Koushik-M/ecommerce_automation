import requests
def test_mock_user():

    response = requests.get(
        "https://mock-server-url/users/1"
    )

    assert response.status_code == 200

    assert response.json()["id"] == 1