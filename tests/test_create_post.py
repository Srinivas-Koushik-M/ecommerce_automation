from api.posts_api import PostsAPI
import pytest

@pytest.mark.api
def test_create_post():
    payload = {
        "title": "Selenium",
        "body": "Learning API Automation",
        "userId": 1
    }

    response = PostsAPI.create_post(payload)

    print(response.status_code)

    data = response.json()

    print(data)

    assert response.status_code == 201
    assert data["title"] == "Selenium"
    assert data["userId"] == 1