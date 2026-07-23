
from __future__ import annotations


def exchange_sort(array: list[int]) -> list[int]:
    """Sort an array in ascending order using exchange sort.

    Args:
        array: List of integers to sort.

    Returns:
        A sorted list.

    Examples:
        >>> exchange_sort([3, 1, 2])
        [1, 2, 3]
    """
    n = len(array)
    for i in range(n - 1):
        for j in range(i + 1, n):
            if array[i] > array[j]:
                array[i], array[j] = array[j], array[i]
    return array
