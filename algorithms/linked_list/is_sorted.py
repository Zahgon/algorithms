
from __future__ import annotations


def is_sorted(head: object | None) -> bool:
    """Check if a linked list is sorted in non-decreasing order.

    Args:
        head: Head node of the linked list (must have .val and .next attrs).

    Returns:
        True if the list is sorted or empty, False otherwise.

    Examples:
        >>> is_sorted(None)
        True
    """
    if not head:
        return True
    current = head
    while current.next:
        if current.val > current.next.val:
            return False
        current = current.next
    return True
