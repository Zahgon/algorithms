
from __future__ import annotations


def first_unique_char(text: str) -> int:
    """Find the index of the first non-repeating character in a string.

    Args:
        text: The input string to search.

    Returns:
        The index of the first unique character, or -1 if none exists.

    Examples:
        >>> first_unique_char("leetcode")
        0
    """
    if len(text) == 1:
        return 0
    banned: list[str] = []
    for index in range(len(text)):
        if (
            all(text[index] != text[other] for other in range(index + 1, len(text)))
            and text[index] not in banned
        ):
            return index
        else:
            banned.append(text[index])
    return -1
