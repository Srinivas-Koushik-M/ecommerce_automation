from api.base_api import BaseAPI

class PostsAPI:

    @staticmethod
    def create_post(payload):
        return BaseAPI.post("posts/add", payload)

    @staticmethod
    def get_post(post_id):
        return BaseAPI.get(f"posts/{post_id}")

    @staticmethod
    def update_post(post_id, payload):
        return BaseAPI.put(
            f"posts/{post_id}",
            payload
        )



    @staticmethod
    def delete_post(post_id):
        return BaseAPI.delete(f"posts/{post_id}")

    @staticmethod
    def get_posts(limit=10, skip=0 ):
        params = {"limit": limit, "skip": skip}
        return BaseAPI.get("posts", params=params)
