
from __future__ import annotations


def selection_sort(array: list[int]) -> list[int]:
    """Sort an array in ascending order using selection sort.

    Args:
        array: List of integers to sort.

    Returns:
        A sorted list.

    Examples:
        >>> selection_sort([3, 1, 2])
        [1, 2, 3]
    """
    for i in range(len(array)):
        minimum = i
        for j in range(i + 1, len(array)):
            if array[j] < array[minimum]:
                minimum = j
        array[minimum], array[i] = array[i], array[minimum]
    return array
