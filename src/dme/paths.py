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
