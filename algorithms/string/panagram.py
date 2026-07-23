
from __future__ import annotations

from string import ascii_lowercase


def panagram(string: str) -> bool:
    """Check if the input string is an English panagram.

    Args:
        string: A sentence to check.

    Returns:
        True if the string contains every English letter, False otherwise.

    Examples:
        >>> panagram("the quick brown fox jumps over the lazy dog")
        True
    """
    letters = set(ascii_lowercase)
    for char in string:
        letters.discard(char.lower())
    return len(letters) == 0
