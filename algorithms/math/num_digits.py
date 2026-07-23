
from __future__ import annotations

import math


def num_digits(n: int) -> int:
    """Count the number of digits in an integer.

    Args:
        n: An integer (negative values use their absolute value).

    Returns:
        The number of digits in n.

    Examples:
        >>> num_digits(12)
        2
        >>> num_digits(0)
        1
        >>> num_digits(-254)
        3
    """
    n = abs(n)
    if n == 0:
        return 1
    return int(math.log10(n)) + 1
