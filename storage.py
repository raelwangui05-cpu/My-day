
import json
from pathlib import Path


# Locate the data folder
DATA_FOLDER = Path(__file__).parent / "data"

# Define the storage files
TASKS_FILE = DATA_FOLDER / "tasks.json"
HISTORY_FILE = DATA_FOLDER / "history.json"
CATEGORIES_FILE = DATA_FOLDER / "categories.json"


def initialize_storage():
    """
    Create the data folder and JSON files if they do not exist.
    """

    DATA_FOLDER.mkdir(parents=True, exist_ok=True)

    files = [
        TASKS_FILE,
        HISTORY_FILE,
        CATEGORIES_FILE
    ]

    for file in files:
        if not file.exists():
            file.write_text("[]", encoding="utf-8")


def load_data(file_path):
    """
    Load information from a JSON file.
    """

    initialize_storage()

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError:
        print(f"Warning: {file_path.name} contains invalid JSON.")
        return []

    except OSError as error:
        print(f"Error reading {file_path.name}: {error}")
        return []


def save_data(file_path, data):
    """
    Save information to a JSON file.
    """

    initialize_storage()

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        return True

    except (OSError, TypeError) as error:
        print(f"Error saving {file_path.name}: {error}")
        return False


def load_tasks():
    """Retrieve saved activities."""
    return load_data(TASKS_FILE)


def save_tasks(tasks):
    """Save activities."""
    return save_data(TASKS_FILE, tasks)


def load_history():
    """Retrieve historical activity records."""
    return load_data(HISTORY_FILE)


def save_history(history):
    """Save historical activity records."""
    return save_data(HISTORY_FILE, history)


def load_categories():
    """Retrieve saved activity categories."""
    return load_data(CATEGORIES_FILE)


def save_categories(categories):
    """Save activity categories."""
    return save_data(CATEGORIES_FILE, categories)
