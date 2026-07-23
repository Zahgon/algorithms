
from __future__ import annotations


def gnome_sort(array: list[int]) -> list[int]:
    """Sort an array in ascending order using gnome sort.

    Args:
        array: List of integers to sort.

    Returns:
        A sorted list.

    Examples:
        >>> gnome_sort([3, 1, 2])
        [1, 2, 3]
    """
    n = len(array)
    index = 0
    while index < n:
        if index == 0 or array[index] >= array[index - 1]:
            index += 1
        else:
            array[index], array[index - 1] = array[index - 1], array[index]
            index -= 1
    return array
