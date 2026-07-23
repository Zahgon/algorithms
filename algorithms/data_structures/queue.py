
from __future__ import annotations

from abc import ABCMeta, abstractmethod
from collections.abc import Iterator


class AbstractQueue(metaclass=ABCMeta):

    def __init__(self) -> None:
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        """Check if the queue is empty.

        Returns:
            True if the queue has no elements.
        """
        return self._size == 0

    @abstractmethod
    def enqueue(self, value: object) -> None:
        pass

    @abstractmethod
    def dequeue(self) -> object:
        pass

    @abstractmethod
    def peek(self) -> object:
        pass

    @abstractmethod
    def __iter__(self) -> Iterator[object]:
        pass


class ArrayQueue(AbstractQueue):

    def __init__(self, capacity: int = 10) -> None:
        """Initialize with a fixed-capacity array.

        Args:
            capacity: Initial capacity of the underlying array.
        """
        super().__init__()
        self._array: list[object | None] = [None] * capacity
        self._front = 0
        self._rear = 0

    def __iter__(self) -> Iterator[object]:
        probe = self._front
        while True:
            if probe == self._rear:
                return
            yield self._array[probe]
            probe += 1

    def enqueue(self, value: object) -> None:
        pass

    def dequeue(self) -> object:
        pass

    def peek(self) -> object:
        pass

    def _expand(self) -> None:
        pass


class QueueNode:

    def __init__(self, value: object) -> None:
        self.value = value
        self.next: QueueNode | None = None


class LinkedListQueue(AbstractQueue):

    def __init__(self) -> None:
        super().__init__()
        self._front: QueueNode | None = None
        self._rear: QueueNode | None = None

    def __iter__(self) -> Iterator[object]:
        probe = self._front
        while True:
            if probe is None:
                return
            yield probe.value
            probe = probe.next

    def enqueue(self, value: object) -> None:
        pass

    def dequeue(self) -> object:
        pass

    def peek(self) -> object:
        pass
