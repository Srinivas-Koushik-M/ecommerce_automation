import json

class APIConfigReader:

    @staticmethod
    def get_base_url(env="qa"):

        with open("config/api_config.json", "r") as file:
            data = json.load(file)

            return data[env]["base_url"]



print(APIConfigReader.get_base_url())