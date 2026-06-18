from api.posts_api import PostsAPI
import pytest

@pytest.mark.api
def test_delete_post():

    response = PostsAPI.delete_post(1)

    print(response.status_code)

    assert response.status_code == 200
