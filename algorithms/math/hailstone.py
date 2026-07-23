
from __future__ import annotations


def hailstone(n: int) -> list[int]:
    """Generate the hailstone sequence from n to 1.

    Args:
        n: The starting positive integer.

    Returns:
        The complete hailstone sequence from n down to 1.

    Examples:
        >>> hailstone(8)
        [8, 4, 2, 1]
        >>> hailstone(10)
        [10, 5, 16, 8, 4, 2, 1]
    """
    sequence = [n]
    while n > 1:
        n = 3 * n + 1 if n % 2 != 0 else int(n / 2)
        sequence.append(n)
    return sequence
