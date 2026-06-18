import requests

class SessionManager():

    _session = requests.Session()

    @classmethod
    def get_session(cls):
        return cls._session
