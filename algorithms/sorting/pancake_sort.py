
from __future__ import annotations


def pancake_sort(array: list[int]) -> list[int]:
    """Sort an array in ascending order using pancake sort.

    Args:
        array: List of integers to sort.

    Returns:
        A sorted list.

    Examples:
        >>> pancake_sort([3, 1, 2])
        [1, 2, 3]
    """
    if len(array) <= 1:
        return array

    for cur in range(len(array), 1, -1):
        index_max = array.index(max(array[0:cur]))
        if index_max + 1 != cur:
            if index_max != 0:
                array[: index_max + 1] = reversed(array[: index_max + 1])
            array[:cur] = reversed(array[:cur])
    return array
