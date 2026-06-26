import json
import os


def _find_keys(obj, targets):
    """Recursively search for target keys in nested dicts/lists.

    Args:
        obj: The data structure to search (dict, list, or scalar).
        targets: Set of key names to find.

    Returns:
        Dict with found keys mapped to their values.
    """
    result = {}
    if isinstance(obj, dict):
        for key, value in obj.items():
            if key in targets:
                result[key] = value
            # Recurse into values that are dicts or lists
            if isinstance(value, (dict, list)):
                nested = _find_keys(value, targets)
                result.update(nested)
    elif isinstance(obj, list):
        for item in obj:
            if isinstance(item, (dict, list)):
                nested = _find_keys(item, targets)
                result.update(nested)
    return result


def credentials_search() -> None:
    """Search logs.json for 'password' and 'secret' keys (nested too).

    Creates credentials.json with found values, if any.
    """
    if not os.path.isfile("logs.json"):
        return

    try:
        with open("logs.json", "r") as f:
            data = json.load(f)
    except (json.JSONDecodeError, ValueError):
        return

    # Empty JSON (None, empty dict, empty list, etc.)
    if not data:
        return

    found = _find_keys(data, {"password", "secret"})
    if not found:
        return

    with open("credentials.json", "w") as f:
        json.dump(found, f, indent=2)
