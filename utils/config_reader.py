import json

class ConfigReader:
    @staticmethod
    def read_config():
        with open("config/config.json", "r") as file:
            return json.load(file)


