
from __future__ import annotations


def check_pangram(input_string: str) -> bool:
    """Check if the input string is a pangram.

    Args:
        input_string: The string to check.

    Returns:
        True if the string contains every letter of the alphabet, False otherwise.

    Examples:
        >>> check_pangram("The quick brown fox jumps over the lazy dog")
        True
    """
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    return all(char in input_string.lower() for char in alphabet)
