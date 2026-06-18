from api.posts_api import PostsAPI
from utils.response_validator import ResponseValidator

def test_api_chaining():

    #Create Post
    # create_payload = {
    #     "title": "Automation testing",
    #     "body": "API Chaining test",
    #     "userId": 1
    # }
    #
    # creat_response = PostsAPI.create_post(create_payload)
    # ResponseValidator.validate_status_code(creat_response, 201)
    #
    # post_id = creat_response.json()["id"]
    # print(post_id)
    # print(f"Created Post ID: {post_id}")
    # print(creat_response.json())
    post_id = 1

    # GET Post
    get_response = PostsAPI.get_post(post_id)
    print(get_response.status_code)
    print(get_response.json())

    #Update Post

    update_payload = {
        "title": "Updated Automation",
        "body": "Updated API Chaining",
        "userId": 1
    }
    print(f"Update Payload: {update_payload}")
    update_response = PostsAPI.update_post(post_id, update_payload)
    print(update_response.json())
    ResponseValidator.validate_status_code(update_response, 200)

    print(update_response.status_code)

    # Delete post

    delete_response = PostsAPI.delete_post(post_id)
    ResponseValidator.validate_status_code(delete_response, 200)

    print(delete_response.status_code)




