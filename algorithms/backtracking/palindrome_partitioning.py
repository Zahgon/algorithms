
from __future__ import annotations

from collections.abc import Generator


def palindromic_substrings(text: str) -> list[list[str]]:
    """Return all palindrome partitions of the input string.

    Args:
        text: The string to partition.

    Returns:
        A list of partitions, each being a list of palindromic substrings.

    Examples:
        >>> palindromic_substrings("abc")
        [['a', 'b', 'c']]
    """
    if not text:
        return [[]]
    results: list[list[str]] = []
    for i in range(len(text), 0, -1):
        substring = text[:i]
        if substring == substring[::-1]:
            for rest in palindromic_substrings(text[i:]):
                results.append([substring] + rest)
    return results


def palindromic_substrings_iter(text: str) -> Generator[list[str], None, None]:
    pass
