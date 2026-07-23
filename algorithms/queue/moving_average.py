
from __future__ import annotations

from collections import deque


class MovingAverage:

    def __init__(self, size: int) -> None:
        """Initialize the moving average calculator.

        Args:
            size: The window size for the moving average.
        """
        self.queue: deque[int] = deque(maxlen=size)

    def next(self, val: int) -> float:
        """Add a value and return the current moving average.

        Args:
            val: The next integer in the data stream.

        Returns:
            The current moving average as a float.
        """
        self.queue.append(val)
        return sum(self.queue) / len(self.queue)
