
from __future__ import annotations


def count(coins: list[int], value: int) -> int:
    """Find the number of coin combinations that add up to value.

    Args:
        coins: List of coin denominations.
        value: Target sum.

    Returns:
        Number of distinct combinations that sum to value.

    Examples:
        >>> count([1, 2, 3], 4)
        4
        >>> count([2, 5, 3, 6], 10)
        5
    """
    dp_array = [1] + [0] * value

    for coin in coins:
        for i in range(coin, value + 1):
            dp_array[i] += dp_array[i - coin]

    return dp_array[value]
