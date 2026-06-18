from api.posts_api import PostsAPI
from utils.response_validator import ResponseValidator

def test_get_posts_with_query_params():
    response = PostsAPI.get_posts(limit=5, skip=0)
    ResponseValidator.validate_status_code(response, 200)

    data = response.json()
    print(data)
    assert len(data["posts"]) == 5
