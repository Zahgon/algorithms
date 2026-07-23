
from __future__ import annotations


def roman_to_int(text: str) -> int:
    """Convert a Roman numeral string to an integer.

    Args:
        text: A valid Roman numeral string.

    Returns:
        The integer value of the Roman numeral, or 0 for an empty string.

    Examples:
        >>> roman_to_int("DCXXI")
        621
        >>> roman_to_int("IV")
        4
        >>> roman_to_int("MCMXCIV")
        1994
        >>> roman_to_int("")
        0
    """
    if not text:
        return 0
    number = 0
    roman_values = {
        "M": 1000,
        "D": 500,
        "C": 100,
        "L": 50,
        "X": 10,
        "V": 5,
        "I": 1,
    }
    for index in range(len(text) - 1):
        if roman_values[text[index]] < roman_values[text[index + 1]]:
            number -= roman_values[text[index]]
        else:
            number += roman_values[text[index]]
    return number + roman_values[text[-1]]
