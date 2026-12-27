import pytest
from roman import to_roman


@pytest.mark.parametrize(
    "number, expected",
    [
        # Basic symbols
        (1, "I"),
        (5, "V"),
        (10, "X"),
        (50, "L"),
        (100, "C"),
        (500, "D"),
        (1000, "M"),
        # Repetition
        (2, "II"),
        (3, "III"),
        (20, "XX"),
        (300, "CCC"),
        # Subtractive notation
        (4, "IV"),
        (9, "IX"),
        (40, "XL"),
        (90, "XC"),
        (400, "CD"),
        (900, "CM"),
        # Combined / complex numbers
        (14, "XIV"),
        (42, "XLII"),
        (99, "XCIX"),
        (1994, "MCMXCIV"),
        (2026, "MMXXVI"),
        (3999, "MMMCMXCIX"),
    ],
)
def test_valid_roman_numerals(number, expected):
    assert to_roman(number) == expected


@pytest.mark.parametrize("bad_value", [0, -1, -100, 4000, 10000])
def test_out_of_range_raises_value_error(bad_value):
    with pytest.raises(ValueError):
        to_roman(bad_value)


@pytest.mark.parametrize("bad_type", [3.5, "10", None, True, False])
def test_non_integer_raises_type_error(bad_type):
    with pytest.raises(TypeError):
        to_roman(bad_type)