
from __future__ import annotations

from collections import deque


class ZigZagIterator:

    def __init__(self, v1: list[int], v2: list[int]) -> None:
        """Initialize with two lists.

        Args:
            v1: First input list.
            v2: Second input list.
        """
        self.queue: deque[list[int]] = deque(lst for lst in (v1, v2) if lst)

    def next(self) -> int:
        """Return the next element in zigzag order.

        Returns:
            The next interleaved element.
        """
        current_list = self.queue.popleft()
        ret = current_list.pop(0)
        if current_list:
            self.queue.append(current_list)
        return ret

    def has_next(self) -> bool:
        pass
