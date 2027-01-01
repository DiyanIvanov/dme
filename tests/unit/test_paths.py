import pytest

from dme.paths import resolve_path, set_path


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


class TestPathWriter:

    @pytest.mark.parametrize(
        "path, value, expected",
        [
            ("metadata.name", "test", {"metadata": {"name": "test"}}),
            ("metadata.description", "example", {"metadata": {"description": "example"}}),
            ("a.b.c.d.e.f.g.h.i.j",100,{"a": {"b": {"c": {"d": {"e": {"f": {"g": {"h": {"i": {"j": 100}}}}}}}}}}),
            ("customer.preferences.notifications.email", True,{"customer": {"preferences": {"notifications": {"email": True}}}}),
        ]
    )
    def test_writer_with_valid_data(self, path, value, expected):
        data = {}
        set_path(data, path, value)
        assert data == expected

    @pytest.mark.parametrize(
        "path, exception",
        [
            ("data..data", ValueError),
            ("", ValueError),
        ]
    )
    def test_writer_with_invalid_path(self, path, exception):
        with pytest.raises(exception):
            data = {}
            set_path(data, path, "test")

    def test_writer_with_existing_path(self):
        data = {
            "metadata": {
                "deep_nested": {
                    "test": 1
                }
            }
        }
        set_path(data, path="metadata.deep_nested.test", value=3)
        assert data == {"metadata": {"deep_nested": {"test": 3}}}

    def test_writer_with_partially_existing_path(self):
        data = {
            "metadata": {
                "deep_nested": {
                    "test": 1
                }
            }
        }
        set_path(data, path="metadata.deep_nested.one_more", value="test")
        assert data == {"metadata": {"deep_nested": {"test": 1, "one_more": "test"}}}

    def test_writer_preserves_existing_data(self):
        data = {
            "metadata": {"test": 1},
        }
        set_path(data, path="test.deep_nested.test", value=3)
        assert data["metadata"]["test"] == 1

    def test_writer_with_single_key(self):
        data = dict()
        set_path(data, "name", "Jesus")
        assert data == {"name": "Jesus"}
