
from __future__ import annotations


def cycle_sort(array: list[int]) -> list[int]:
    """Sort an array in ascending order using cycle sort.

    Args:
        array: List of integers to sort.

    Returns:
        A sorted list.

    Examples:
        >>> cycle_sort([3, 1, 2])
        [1, 2, 3]
    """
    length = len(array)

    for start in range(length - 1):
        item = array[start]

        position = start
        for i in range(start + 1, length):
            if array[i] < item:
                position += 1

        if position == start:
            continue

        while item == array[position]:
            position += 1
        array[position], item = item, array[position]

        while position != start:
            position = start
            for i in range(start + 1, length):
                if array[i] < item:
                    position += 1

            while item == array[position]:
                position += 1
            array[position], item = item, array[position]

    return array
