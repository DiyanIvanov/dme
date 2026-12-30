from textwrap import indent
from typing import Any


def resolve_path(data: dict[str, Any], path: str) -> Any:
    """
    Resolve a value from a nested dictionary using dot notation.

    Args:
        data (dict): A nested dictionary.
        path (str): The path to resolve.
    Returns:
        Any: The resolved value.
    """
    keys = path.split(".")

    if not all(keys):
        raise ValueError(f"Invalid path: '{path}'")

    result = data
    for key in keys:
        
        if not isinstance(result, dict):
            raise TypeError(f"Cannot resolve '{key}' in path '{path}': expected a dictionary.")

        if key in result:
            result = result[key]
        else:
            raise KeyError(f"Invalid path: {path}, element `{key}` does not exist.")

    return result

def set_path(data: dict[str, Any], path: str, value: Any) -> None:
    """
    Set a value in nested dictionary using dot notation.

    Args:
        data (dict): A nested dictionary.
        path (str): The path to set.
        value: The value to set.

    Returns:
        None
    """
    keys = path.split(".")

    if not all(keys):
        raise ValueError(f"Invalid path: '{path}'")

    current = data
    last_key = keys[-1]
    keys = keys[:-1]
    for key in keys:
        if key not in current:
            current[key] = dict()

        if not isinstance(current[key], dict):
            raise TypeError(f"Cannot set '{key}' in path '{path}': expected a dictionary.")

        current = current[key]

    if not isinstance(current, dict):
        raise TypeError("The destination must be a dictionary.")

    current[last_key] = value
