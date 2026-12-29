import pytest

from dme.paths import resolve_path


class TestPathResolver:

    @pytest.fixture
    def data(self):
        return {
            "metadata": {
                "name": "test",
                "description": "example",
            },
            "customer": {
                "id": 123,
                "address": {
                    "city": "London"
                }
            }
        }

    @pytest.mark.parametrize(
        "path, expected",
        [
            ("metadata.name", "test"),
            ("metadata.description", "example"),
            ("customer.id", 123),
            ("customer.address.city", "London"),
            ("customer.address", {"city": "London"}),
        ]
    )
    def test_resolve_path_with_valid_data(self, data, path, expected):
        result = resolve_path(data, path)
        assert result == expected


    @pytest.mark.parametrize(
        "path, exception", [
            ("metadata.invalid", KeyError),
            ("unknown", KeyError),
            ("customer.address.country", KeyError),
            ("", ValueError),
            (".metadata", ValueError),
            ("metadata.", ValueError),
            ("metadata..name", ValueError),
            ("customer.id.value", TypeError),
        ]
    )
    def test_resolve_path_with_invalid_path(self, data, path, exception):
        with pytest.raises(exception):
            resolve_path(data, path)
