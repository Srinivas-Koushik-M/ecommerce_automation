from api.posts_api import PostsAPI
from utils.response_validator import ResponseValidator

def test_get_single_post():

    post_id = 1

    response = PostsAPI.get_post(post_id)

    ResponseValidator.validate_status_code(response, 200)

    data = response.json()
    print(data)
    assert data["id"] == post_id

def test_invalid_post():

    response = PostsAPI.get_post(999999)

    assert response.status_code == 404