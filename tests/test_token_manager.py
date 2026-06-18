from utils.token_manager import TokenManager

def test_token_manager():

    TokenManager.set_token("test123")
    assert TokenManager.get_token() == "test123"
