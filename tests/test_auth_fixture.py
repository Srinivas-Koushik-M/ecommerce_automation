from utils.token_manager import TokenManager


def test_auth_fixture(auth_token):

    token = TokenManager.get_token()

    print(token)

    assert token is not None

