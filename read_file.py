import json
import os


def get_recipes(file_name: str) -> list[dict]:
    """Read a JSON file containing recipes and return a list of dictionaries.

    Args:
        file_name: Path to the JSON file.

    Returns:
        List of recipe dictionaries.

    Raises:
        FileNotFoundError: If the file does not exist.
        json.JSONDecodeError: If the file contains invalid JSON.
    """
    if not os.path.isfile(file_name):
        raise FileNotFoundError(f"Recipe file not found: {file_name}")

    with open(file_name, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(
                f"Invalid JSON in recipe file: {e.msg}", e.doc, e.pos
            )
