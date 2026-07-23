
from __future__ import annotations

from abc import ABCMeta, abstractmethod
from collections.abc import Iterator


class AbstractStack(metaclass=ABCMeta):

    def __init__(self) -> None:
        self._top = -1

    def __len__(self) -> int:
        return self._top + 1

    def __str__(self) -> str:
        result = " ".join(map(str, self))
        return "Top-> " + result

    def is_empty(self) -> bool:
        """Check if the stack is empty.

        Returns:
            True if the stack has no elements.
        """
        return self._top == -1

    @abstractmethod
    def __iter__(self) -> Iterator[object]:
        pass

    @abstractmethod
    def push(self, value: object) -> None:
        pass

    @abstractmethod
    def pop(self) -> object:
        pass

    @abstractmethod
    def peek(self) -> object:
        pass


class ArrayStack(AbstractStack):

    def __init__(self, size: int = 10) -> None:
        """Initialize with a fixed-size array.

        Args:
            size: Initial capacity of the underlying array.
        """
        super().__init__()
        self._array: list[object | None] = [None] * size

    def __iter__(self) -> Iterator[object]:
        probe = self._top
        while True:
            if probe == -1:
                return
            yield self._array[probe]
            probe -= 1

    def push(self, value: object) -> None:
        pass

    def pop(self) -> object:
        """Remove and return the top element.

        Returns:
            The top element.

        Raises:
            IndexError: If the stack is empty.
        """
        if self.is_empty():
            raise IndexError("Stack is empty")
        value = self._array[self._top]
        self._top -= 1
        return value

    def peek(self) -> object:
        pass

    def _expand(self) -> None:
        pass


class StackNode:

    def __init__(self, value: object) -> None:
        self.value = value
        self.next: StackNode | None = None


class LinkedListStack(AbstractStack):

    def __init__(self) -> None:
        super().__init__()
        self.head: StackNode | None = None

    def __iter__(self) -> Iterator[object]:
        probe = self.head
        while True:
            if probe is None:
                return
            yield probe.value
            probe = probe.next

    def push(self, value: object) -> None:
        pass

    def pop(self) -> object:
        """Remove and return the top element.

        Returns:
            The top element.

        Raises:
            IndexError: If the stack is empty.
        """
        if self.is_empty():
            raise IndexError("Stack is empty")
        value = self.head.value
        self.head = self.head.next
        self._top -= 1
        return value

    def peek(self) -> object:
        pass
