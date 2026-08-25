import json
from pathlib import Path


DATA_FILE = Path("estate_data.json")


def create_empty_data():
    return {
        "members": []
    }


def save_data(data):
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    except OSError:
        print("Sorry, the estate data could not be saved.")


def load_data():
    if not DATA_FILE.exists():
        return create_empty_data()

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, dict):
            raise ValueError

        if "members" not in data:
            raise ValueError

        if not isinstance(data["members"], list):
            raise ValueError

        return data

    except (json.JSONDecodeError, OSError, ValueError):
        print()
        print("WARNING: The estate data file is corrupted or invalid.")
        print("The program will start with a fresh data set.")
        print()

        return create_empty_data()
