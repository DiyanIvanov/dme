from decimal import Decimal, InvalidOperation

import pytest
from dme.transformations.functions import *

class TestTransformations:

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
            (lowercase, "", ""),
            (uppercase, "", ""),
            (trim, "\t hello \n", "hello"),
            (remove_whitespace, "hello\tworld\n", "helloworld"),
            (normalise_whitespace, "  hello   world  ", "hello world"),
            (snake_case, "  Hello   World  ", "hello_world"),
            (kebab_case, "  Hello   World  ", "hello-world"),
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
            (to_decimal, "1.2", Decimal("1.2")),
            (to_bool, " TRUE ", True),
            (to_bool, " FALSE ", False),
            (to_int, "-10", -10),
        ]
    )
    def test_type_conversions(self, func, value, expected):
        result = func(value)
        assert result == expected
        assert type(result) == type(expected)

    @pytest.mark.parametrize(
        "func, value, exception",
        [
            (to_bool, "", ValueError),
            (to_bool, "invalid", ValueError),
            (to_int, "abc", ValueError),
            (to_int, "1.5", ValueError),
            (to_float, "abc", ValueError),
            (to_decimal, "abc", InvalidOperation),
        ]
    )
    def test_type_conversions_with_invalid_data(self, func, value, exception):
        with pytest.raises(Exception):
            func(value)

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
            (absolute, 10, 10),
            (absolute, 0, 0),
            (negate, 0, 0),
            (round_up, -1.5, -1),
            (round_down, -1.5, -2),
        ]
    )
    def test_numeric_transformations(self, func, value, expected):
        assert func(value) == expected