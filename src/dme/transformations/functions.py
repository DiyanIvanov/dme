import decimal
from math import ceil, floor

# string manipulations
def lowercase(s: str) -> str:
    return s.lower()

def uppercase(s: str) -> str:
    return s.upper()

def capitalize_string(s: str) -> str:
    return s.capitalize()

def capitalize_words(s: str) -> str:
    return s.title()

def trim(s: str) -> str:
    return s.strip()

def remove_whitespace(s: str) -> str:
    return ''.join(s.split())

def normalise_whitespace(s: str) -> str:
    words = s.split()
    return ' '.join(words)

def snake_case(s: str) -> str:
    words = s.lower().split()
    return '_'.join(words)

def kebab_case(s: str) -> str:
    words = s.lower().split()
    return '-'.join(words)


# Type conversions
def to_int(s: str) -> int:
    return int(s)

def to_float(s: str) -> float:
    return float(s)

def to_string(num: int | float) -> str:
    return str(num)

def to_bool(s: str) -> bool:
    value = s.lower().strip()
    if value in ('true', 'yes', '1'):
        return True

    if value in ('false', 'no', '0'):
        return False

    raise ValueError(f"Cannot convert {value} to boolean")

def to_decimal(s: str) -> decimal.Decimal:
    return decimal.Decimal(s)

# numeric transformations
def absolute(num) -> int | float:
    return abs(num)

def negate(num) -> int | float:
    return num * -1

def round_up(num) -> int:
    return ceil(num)

def round_down(num) -> int:
    return floor(num)

