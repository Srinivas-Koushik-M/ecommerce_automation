import pytest
from api.posts_api import PostsAPI

@pytest.mark.api
def test_update_post():

    payload = {
        "id": 1,
        "title": "Updated Selenium",
        "body": "Updated API Automation",
        "userId": 1
    }

    response = PostsAPI.update_post(1, payload)

    data = response.json()

    print(response.status_code)
    print(data)
    
    assert  response.status_code == 200
    assert data["title"] == "Updated Selenium"
    assert data["body"] == "Updated API Automation"