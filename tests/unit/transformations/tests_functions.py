from decimal import Decimal

import pytest
from dme.transformations.functions import *

class TestStringTransformations:

    @pytest.mark.parametrize(
        "func, value, expected",
        [
            (lowercase, "HELLO", "hello"),
            (uppercase, "hello", "HELLO"),
            (capitalize_string, "hello world", "Hello world"),
            (capitalize_words, "hello world", "Hello World"),
            (trim, "  hello  ", "hello"),
            (remove_whitespace, "hello world", "helloworld"),
            (normalise_whitespace, "hello   world", "hello world"),
            (snake_case, "Hello World", "hello_world"),
            (kebab_case, "Hello World", "hello-world"),
        ]
    )
    def test_string_transformations(self, func, value, expected):
        assert func(value) == expected

    @pytest.mark.parametrize(
        "func, value, expected",
        [
            (to_int, "11", 11),
            (to_float, "1.2", 1.2),
            (to_string, 1223, "1223"),
            (to_bool, "true", True),
            (to_bool, "1", True),
            (to_bool, "Yes", True),
            (to_bool, "false", False),
            (to_bool, "0", False),
            (to_bool, "No", False),
            (to_decimal, "1.2", Decimal("1.2"))
        ]
    )
    def test_type_conversions(self, func, value, expected):
        assert func(value) == expected

    def test_to_bool_with_invalid_data(self):
        with pytest.raises(ValueError):
            to_bool("")

    @pytest.mark.parametrize(
        "func, value, expected",
        [
            (absolute, -1.326, 1.326),
            (negate, -1, 1),
            (negate, 2, -2),
            (round_up, 1.5, 2),
            (round_up, 3, 3),
            (round_down, 2.5, 2),
            (round_down, 2, 2),
        ]
    )
    def test_numeric_transformations(self, func, value, expected):
        assert func(value) == expected