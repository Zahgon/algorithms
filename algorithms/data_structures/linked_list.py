
from __future__ import annotations


class SinglyLinkedListNode:

    def __init__(self, value: object) -> None:
        self.value = value
        self.next: SinglyLinkedListNode | None = None


class DoublyLinkedListNode:

    def __init__(self, value: object) -> None:
        self.value = value
        self.next: DoublyLinkedListNode | None = None
        self.prev: DoublyLinkedListNode | None = None
