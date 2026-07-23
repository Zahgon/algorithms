
from __future__ import annotations

from heapq import heapify, heappop, heapreplace


class ListNode:

    def __init__(self, val: int) -> None:
        self.val = val
        self.next: ListNode | None = None


def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:
    pass
