import inspect
from collections.abc import Callable
from typing import Any
from dme.transformations import functions

class TransformationRegistry:

    def __init__(self):
        self.transformations: dict[str, Callable[[Any], Any]] = dict()

    def register(self,name, func: Callable[[Any], Any]) -> None:
        """
        Register a transformation

        Args:
             name (str): Name of the transformation
             func (Callable[[Any], Any]): Function to apply to the transformation

        Returns:
            None

        Raises:
            ValueError: If the transformation is already registered
            ValueError: If transformation name is empty string
            ValueError: If transformation function is not a callable
        """
        if name in self.transformations:
            raise ValueError(f"Transformation {name} already registered")

        if name == '':
            raise ValueError(f"Name cannot be empty string")

        if not isinstance(func, Callable):
            raise ValueError(f"Function {name} must be a callable")

        self.transformations[name] = func

    def get(self, name: str) -> Callable[[Any], Any]:
        """
        Get a transformation function

        Args:
             name (str): Name of the transformation

        Returns:
            Callable[[Any], Any]: The transformation function

        Raises:
            ValueError: If the name is not valid
        """
        if name not in self.transformations:
            raise ValueError(f"Transformation {name} not registered")

        return self.transformations[name]


def create_empty_registry() -> TransformationRegistry:
    """
    Creates an empty registry without any transformation functions

    Returns:
        TransformationRegistry
    """
    return TransformationRegistry()

def create_default_registry() -> TransformationRegistry:
    """
    Creates a default registry including all build in transformations

    Returns:
        TransformationRegistry
    """
    registry = create_empty_registry()

    for name, func in inspect.getmembers(functions, inspect.isfunction):
        if func.__module__ == functions.__name__ and not name.startswith("_"):
            registry.register(name, func)

    return registry

