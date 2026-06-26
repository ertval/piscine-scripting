import json


def merge_two(first_dict):
    """Merge first_dict with user-provided key-value pairs and return as JSON."""
    result = first_dict.copy()

    while True:
        key = input("Add a new entry:\nkey: ")
        if key == "exit":
            break
        value = input("value: ")
        result[key] = int(value)

    return json.dumps(result)
