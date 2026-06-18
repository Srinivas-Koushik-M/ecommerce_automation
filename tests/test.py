

from utils.json_reader import JsonReader


def test_test():
    data = JsonReader.read_json("test_data/login_data.json")
    print("Framework setup successful")

    # Explicitly hint the type to satisfy the linter/IDE
    test_cases: list[tuple[str, str, str]] = [
        (tc["username"], tc["password"], tc["expected"])
        for tc in data["test_cases"]
    ]

    print(test_cases)
    print("test)")

test_test()