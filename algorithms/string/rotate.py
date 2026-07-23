
from __future__ import annotations


def rotate(text: str, positions: int) -> str:
    """Rotate a string left by k positions using repeated string approach.

    Args:
        text: The string to rotate.
        positions: The number of positions to rotate left.

    Returns:
        The rotated string.

    Examples:
        >>> rotate("hello", 2)
        'llohe'
    """
    long_string = text * (positions // len(text) + 2)
    if positions <= len(text):
        return long_string[positions : positions + len(text)]
    else:
        return long_string[positions - len(text) : positions]


def rotate_alt(string: str, positions: int) -> str:
    """Rotate a string left by k positions using modular arithmetic.

    Args:
        string: The string to rotate.
        positions: The number of positions to rotate left.

    Returns:
        The rotated string.

    Examples:
        >>> rotate_alt("hello", 2)
        'llohe'
    """
    positions = positions % len(string)
    return string[positions:] + string[:positions]
