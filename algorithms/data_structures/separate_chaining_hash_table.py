
from __future__ import annotations


class _Node:

    def __init__(
        self,
        key: object = None,
        value: object = None,
        next_node: _Node | None = None,
    ) -> None:
        self.key = key
        self.value = value
        self.next = next_node


class SeparateChainingHashTable:

    _empty = None

    def __init__(self, size: int = 11) -> None:
        """Initialize the hash table.

        Args:
            size: Number of buckets.
        """
        self.size = size
        self._len = 0
        self._table: list[_Node | None] = [self._empty] * size

    def put(self, key: object, value: object) -> None:
        """Insert or update a key-value pair.

        Args:
            key: The key to insert.
            value: The value associated with the key.
        """
        hash_ = self.hash(key)
        node_ = self._table[hash_]
        if node_ is self._empty:
            self._table[hash_] = _Node(key, value)
        else:
            while node_.next is not None:
                if node_.key == key:
                    node_.value = value
                    return
                node_ = node_.next
            node_.next = _Node(key, value)
        self._len += 1

    def get(self, key: object) -> object | None:
        """Retrieve the value for a given key.

        Args:
            key: The key to look up.

        Returns:
            The associated value, or None if the key is not found.
        """
        hash_ = self.hash(key)
        node_ = self._table[hash_]
        while node_ is not self._empty:
            if node_.key == key:
                return node_.value
            node_ = node_.next
        return None

    def del_(self, key: object) -> None:
        pass

    def hash(self, key: object) -> int:
        pass

    def __len__(self) -> int:
        return self._len

    def __getitem__(self, key: object) -> object | None:
        return self.get(key)

    def __delitem__(self, key: object) -> None:
        return self.del_(key)

    def __setitem__(self, key: object, value: object) -> None:
        self.put(key, value)
