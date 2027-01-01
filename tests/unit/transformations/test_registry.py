import pytest

from dme.transformations.functions import uppercase
from dme.transformations.registry import create_empty_registry, create_empty_registry, create_default_registry


class TestRegistry:

    def test_empty_registry_factory_returns_empty_object(self):
        registry = create_empty_registry()
        assert registry.transformations == {}

    def test_default_registry_returns_object_with_transformations(self):
        registry = create_default_registry()
        assert len(registry.transformations) > 0

    def test_registering_transformation_with_valid_registry(self):
        registry = create_empty_registry()

        registry.register("uppercase", uppercase)

        transformation = registry.get("uppercase")
        assert "HELLO" == transformation("hello")

    def test_registering_same_transformation_twice(self):
        registry = create_empty_registry()
        registry.register("uppercase", uppercase)

        with pytest.raises(ValueError):
            registry.register("uppercase", uppercase)

    def test_registering_transformation_with_empty_name(self):
        registry = create_empty_registry()

        with pytest.raises(ValueError):
            registry.register("", uppercase)

    def test_registering_non_callable(self):
        registry = create_empty_registry()

        with pytest.raises(ValueError):
            registry.register("uppercase", "uppercase")

    def test_getting_non_existing_transformation(self):
        registry = create_empty_registry()

        with pytest.raises(ValueError):
            transformation = registry.get("uppercase")