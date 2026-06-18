import pytest
from api.posts_api import PostsAPI
from utils.response_validator import ResponseValidator


@pytest.mark.parametrize(
    "post_id",
    [1, 2, 3, 4, 5]
)
def test_get_post(post_id):

    response = PostsAPI().get_post(post_id)
    ResponseValidator.validate_status_code(response, 200)
    data = response.json()
    assert data["id"] == post_id